// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

// UniswapX fill contract for an RFQ quoter (candidate #371). Fills a won order atomically: the reactor sends the swapper's input
// tokens here, reactorCallback swaps them through ONE fixed aggregator router (set at deployment), approves the output tokens to the
// reactor, and the reactor pays the swapper. Any surplus stays here for the owner. Struct layout mirrors UniswapX
// src/base/ReactorStructs.sol (main, read 2026-11-29) so the callback selector matches the reactor's call.
// NOT DEPLOYED. Deployment needs Jx's wallet, Uniswap's quoter approval and a fork test on Arbitrum first.

struct OrderInfo {
    address reactor;
    address swapper;
    uint256 nonce;
    uint256 deadline;
    address additionalValidationContract;
    bytes additionalValidationData;
}

struct InputToken {
    address token;
    uint256 amount;
    uint256 maxAmount;
}

struct OutputToken {
    address token;
    uint256 amount;
    address recipient;
}

struct ResolvedOrder {
    OrderInfo info;
    InputToken input;
    OutputToken[] outputs;
    bytes sig;
    bytes32 hash;
}

struct SignedOrder {
    bytes order;
    bytes sig;
}

interface IReactorMin {
    function executeWithCallback(SignedOrder calldata order, bytes calldata callbackData) external payable;
}

interface IERC20Min {
    function balanceOf(address) external view returns (uint256);
}

contract UniswapXExecutor {
    error NotCaller();
    error NotReactor();
    error NotOwner();
    error SwapFailed();
    error CallFailed();

    address public immutable reactor;
    address public immutable router;
    address public immutable caller;
    address public immutable owner;

    constructor(address _reactor, address _router, address _caller, address _owner) {
        reactor = _reactor;
        router = _router;
        caller = _caller;
        owner = _owner;
    }

    modifier onlyCaller() {
        if (msg.sender != caller) revert NotCaller();
        _;
    }

    modifier onlyReactor() {
        if (msg.sender != reactor) revert NotReactor();
        _;
    }

    modifier onlyOwner() {
        if (msg.sender != owner) revert NotOwner();
        _;
    }

    function execute(SignedOrder calldata order, bytes calldata callbackData) external onlyCaller {
        IReactorMin(reactor).executeWithCallback(order, callbackData);
    }

    /// @param callbackData abi.encode(address[] approveForRouter, address[] approveForReactor, bytes swapCalldata)
    function reactorCallback(ResolvedOrder[] calldata, bytes calldata callbackData) external onlyReactor {
        (address[] memory toRouter, address[] memory toReactor, bytes memory swap) =
            abi.decode(callbackData, (address[], address[], bytes));
        for (uint256 i = 0; i < toRouter.length; i++) {
            _approve(toRouter[i], router);
        }
        (bool ok,) = router.call(swap);
        if (!ok) revert SwapFailed();
        for (uint256 i = 0; i < toReactor.length; i++) {
            _approve(toReactor[i], reactor);
        }
        if (address(this).balance > 0) {
            (bool s,) = reactor.call{value: address(this).balance}("");
            if (!s) revert CallFailed();
        }
    }

    function sweep(address token, address to) external onlyOwner {
        uint256 bal = IERC20Min(token).balanceOf(address(this));
        (bool ok, bytes memory r) = token.call(abi.encodeWithSignature("transfer(address,uint256)", to, bal));
        if (!ok || (r.length > 0 && !abi.decode(r, (bool)))) revert CallFailed();
    }

    function withdrawETH(address to) external onlyOwner {
        (bool ok,) = to.call{value: address(this).balance}("");
        if (!ok) revert CallFailed();
    }

    function _approve(address token, address spender) internal {
        (bool ok, bytes memory r) = token.call(abi.encodeWithSignature("approve(address,uint256)", spender, type(uint256).max));
        if (!ok || (r.length > 0 && !abi.decode(r, (bool)))) revert CallFailed();
    }

    receive() external payable {}
}
