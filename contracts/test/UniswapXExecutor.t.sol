// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import "../src/UniswapXExecutor.sol";

interface Vm {
    function prank(address) external;
    function expectRevert(bytes4) external;
}

contract MockERC20 {
    mapping(address => uint256) public balanceOf;
    mapping(address => mapping(address => uint256)) public allowance;

    function mint(address to, uint256 a) external { balanceOf[to] += a; }
    function approve(address s, uint256 a) external returns (bool) { allowance[msg.sender][s] = a; return true; }
    function transfer(address to, uint256 a) external returns (bool) { balanceOf[msg.sender] -= a; balanceOf[to] += a; return true; }
    function transferFrom(address f, address to, uint256 a) external returns (bool) {
        if (allowance[f][msg.sender] != type(uint256).max) allowance[f][msg.sender] -= a;
        balanceOf[f] -= a;
        balanceOf[to] += a;
        return true;
    }
}

// swaps tokenIn -> tokenOut at a fixed rate (out per 1e18 in), pulling from msg.sender
contract MockRouter {
    function swap(MockERC20 tin, MockERC20 tout, uint256 amt, uint256 rate) external {
        tin.transferFrom(msg.sender, address(this), amt);
        tout.mint(msg.sender, amt * rate / 1e18);
    }
}

// minimal reactor: pushes the swapper's input to the filler contract, calls back, then pulls the outputs to the recipient
contract MockReactor {
    MockERC20 public tin;
    MockERC20 public tout;
    uint256 public inAmt;
    uint256 public outAmt;
    address public swapper;

    constructor(MockERC20 _in, MockERC20 _out) { tin = _in; tout = _out; }

    function setOrder(address _swapper, uint256 _in, uint256 _out) external { swapper = _swapper; inAmt = _in; outAmt = _out; }

    function executeWithCallback(SignedOrder calldata, bytes calldata cb) external payable {
        tin.mint(msg.sender, inAmt); // stands in for the Permit2 transfer from the swapper
        ResolvedOrder[] memory ro = new ResolvedOrder[](1);
        ro[0].input = InputToken(address(tin), inAmt, inAmt);
        ro[0].outputs = new OutputToken[](1);
        ro[0].outputs[0] = OutputToken(address(tout), outAmt, swapper);
        UniswapXExecutor(payable(msg.sender)).reactorCallback(ro, cb);
        tout.transferFrom(msg.sender, swapper, outAmt);
    }
}

contract UniswapXExecutorTest {
    Vm constant vm = Vm(address(uint160(uint256(keccak256("hevm cheat code")))));
    MockERC20 tin;
    MockERC20 tout;
    MockRouter router;
    MockReactor reactor;
    UniswapXExecutor ex;
    address constant CALLER = address(0xCA11);
    address constant OWNER = address(0x0E);
    address constant SWAPPER = address(0x5A);

    function setUp() public {
        tin = new MockERC20();
        tout = new MockERC20();
        router = new MockRouter();
        reactor = new MockReactor(tin, tout);
        ex = new UniswapXExecutor(address(reactor), address(router), CALLER, OWNER);
    }

    function _cb(uint256 amt, uint256 rate) internal view returns (bytes memory) {
        address[] memory toRouter = new address[](1);
        toRouter[0] = address(tin);
        address[] memory toReactor = new address[](1);
        toReactor[0] = address(tout);
        return abi.encode(toRouter, toReactor, abi.encodeCall(MockRouter.swap, (tin, tout, amt, rate)));
    }

    function testFillKeepsSurplus() public {
        reactor.setOrder(SWAPPER, 1e18, 2990e6); // swapper gets 2,990; route yields 3,000
        vm.prank(CALLER);
        ex.execute(SignedOrder("", ""), _cb(1e18, 3000e6));
        require(tout.balanceOf(SWAPPER) == 2990e6, "swapper paid");
        require(tout.balanceOf(address(ex)) == 10e6, "surplus kept");
        vm.prank(OWNER);
        ex.sweep(address(tout), OWNER);
        require(tout.balanceOf(OWNER) == 10e6, "swept");
    }

    function testRouteShortfallReverts() public {
        reactor.setOrder(SWAPPER, 1e18, 3010e6); // quote above what the route yields -> whole fill reverts, nothing lost
        vm.prank(CALLER);
        (bool ok,) = address(ex).call(abi.encodeCall(UniswapXExecutor.execute, (SignedOrder("", ""), _cb(1e18, 3000e6))));
        require(!ok, "must revert");
    }

    function testOnlyCaller() public {
        vm.expectRevert(UniswapXExecutor.NotCaller.selector);
        ex.execute(SignedOrder("", ""), _cb(1e18, 3000e6));
    }

    function testOnlyReactor() public {
        ResolvedOrder[] memory ro = new ResolvedOrder[](0);
        vm.expectRevert(UniswapXExecutor.NotReactor.selector);
        ex.reactorCallback(ro, _cb(1e18, 3000e6));
    }

    function testOnlyOwnerSweep() public {
        vm.expectRevert(UniswapXExecutor.NotOwner.selector);
        ex.sweep(address(tout), address(this));
    }

    function testCallbackSelectorMatchesUniswapX() public pure {
        // UniswapX IReactorCallback.reactorCallback(ResolvedOrder[],bytes) with ResolvedOrder =
        // ((address,address,uint256,uint256,address,bytes),(address,uint256,uint256),(address,uint256,address)[],bytes,bytes32)
        bytes4 expected = bytes4(keccak256(
            "reactorCallback(((address,address,uint256,uint256,address,bytes),(address,uint256,uint256),(address,uint256,address)[],bytes,bytes32)[],bytes)"
        ));
        require(UniswapXExecutor.reactorCallback.selector == expected, "selector");
    }

    function testPythonCallbackEncodingDecodes() public pure {
        bytes memory enc = hex"000000000000000000000000000000000000000000000000000000000000006000000000000000000000000000000000000000000000000000000000000000a000000000000000000000000000000000000000000000000000000000000000e0000000000000000000000000000000000000000000000000000000000000000100000000000000000000000082af49447d8a07e3bd95bd0d56f35241523fbab10000000000000000000000000000000000000000000000000000000000000001000000000000000000000000af88d065e77c8cc2239327c5edb3a432268e58310000000000000000000000000000000000000000000000000000000000000005deadbeef01000000000000000000000000000000000000000000000000000000";
        (address[] memory a, address[] memory b, bytes memory c) = abi.decode(enc, (address[], address[], bytes));
        require(a.length == 1 && a[0] == 0x82aF49447D8a07e3bd95BD0d56f35241523fBab1, "router approvals");
        require(b.length == 1 && b[0] == 0xaf88d065e77c8cC2239327C5EDb3A432268e5831, "reactor approvals");
        require(c.length == 5 && c[0] == 0xde && c[4] == 0x01, "swap bytes");
    }
}
