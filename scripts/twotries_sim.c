/* TWOTRIES: the random-year simulator of scripts/twotries_20261229.py `sim` for the bot's own kind of rule. gcc -O3 -march=native -fopenmp -shared -fPIC */
#include <math.h>
#include <stdint.h>
#include <string.h>

typedef struct {
    int64_t fp, last, nr, r0, L0, kind, need, wait, pwait, arrive, trail, daybal, days, pdays, qdays, pback, refund, reset2, clean, nhi;
    double K, least, lev[2], fr, fee, act, split, hi0, hi1, cons, buffer, daily, dd, ev[2][5], unit;
} Par;

/* tab[money state][phase][band + 4*messy]; fu = low risk, risk, pause, balance from which `risk` counts, smallest first request */
void simc(const Par *P, int64_t H, int64_t T, const int32_t *X, const double *S, const double *PX, const double *PT, const double *MA, const double *MF,
          const uint8_t *cl, const uint8_t *v0, const uint8_t *v1, const double *nw, const double *tab, const double *fu, const double *cont, double *out)
{
#pragma omp parallel for schedule(static)
    for (int64_t j = 0; j < H; j++) {
        int r = P->r0, ph = 0, start = 0, left = 0, pd = 0, days = 0;
        double bal = 0, peak = 0, best = 0, cash = -P->fee, day = NAN, first = NAN;
        for (int t = 0; t < T; t++) {
            int i = X[j * T + t];
            if (i < 0 || t < start) continue;
            int f = ph == P->last;
            const double *E = P->ev[f ? 0 : ph];
            double rk, need = 0;
            int stay = 0;
            if (f) {
                rk = (P->clean && !cl[i]) || (bal - P->buffer >= fu[2] && left > 1) ? 0. : bal < fu[3] ? fu[0] : fu[1];
            } else {
                int b = bal <= -E[2] / 3 + 1e-12 ? 0 : bal < -1e-9 ? 1 : bal < E[0] / 2 - 1e-9 ? 2 : 3;
                rk = tab[(r * 2 + ph) * 8 + b + (cl[i] ? 0 : 4)];
                need = E[0] + .0005 - bal;
                if (need <= 0) {
                    need = pd < E[4] ? .0055 : 0.;
                    stay = need == 0;
                } else if (pd < E[4] && need < .0055)
                    need = .0055;
            }
            double lev = P->lev[f], u = fmin(rk * P->K / S[i], lev * P->K / PX[i]);
            if (P->fp) u = floor(u / P->unit + 1e-9) * P->unit;
            u /= P->K;
            double cost = u * P->fr * PX[i], net = u * PT[i] - cost, mae = MA[i] * u + cost, mfe = MF[i] * u;
            if (f && nw[i] != 0 && net > 0) net = u * PT[i] * (1 + nw[i]) - cost;
            else if (net > 0 && (f ? v1[i] : v0[i])) net = 0;
            int did = u > 0;
            if (!f && need > 0 && mfe >= need + cost && did) net = need;
            if (stay) net = 0, mae = 0, did = 1;
            double floor_ = f ? (P->trail ? fmin(0., fmax(-P->dd, peak - P->dd)) : -P->dd) : -E[2];
            if (did && !stay && (bal - mae <= floor_ + 1e-12 || mae >= (f ? P->daily : E[1]) * (1 + (P->daybal ? bal : 0.)))) {
                int r2 = P->act > 0 && !f ? r : r + 1, h2 = ph == 1 && !f && P->reset2 ? 1 : 0;
                if (r2 >= P->nr) break;
                cash -= P->fee;
                r = r2, ph = h2, bal = peak = best = 0, pd = days = 0, start = t + 1;
                continue;
            }
            if (did) {
                bal += net;
                days++;
                if (net > best) best = net;
                pd += net >= .005;
            }
            if (bal > peak) peak = bal;
            if (!f) {
                if (bal >= E[0] && pd >= E[4] && days >= E[3]) {
                    ph++;
                    int g = ph == P->last;
                    start = t + 1 + (g ? P->wait : P->pwait);
                    left = P->L0;
                    if (g) {
                        if (P->pback) cash += P->fee, r--;
                        cash -= P->act;
                    }
                    bal = g && P->fp ? -.0001 : 0.;
                    pd = days = 0, best = peak = 0;
                }
                continue;
            }
            if (left > 0) left--;
            double y = bal - P->buffer;
            int64_t pn = P->pdays > P->qdays ? P->pdays : P->qdays;
            if (left == 0 && y >= fmax(P->least, fu[4]) - 1e-9 && days >= P->days && pd >= pn && (P->cons == 0 || best <= P->cons * bal + 1e-9)) {
                double v = (P->nhi && y >= P->hi0 - 1e-9 ? P->hi1 : P->split) * y * P->K;
                if (v < 500) v -= 15;
                double d = (t + P->arrive) * 1.4;
                day = d, first = v;
                if (d <= 365) cash += v + (P->refund ? P->fee : 0.) + cont[(int)(365 - d)];
                break;
            }
        }
        out[j * 3] = cash, out[j * 3 + 1] = day, out[j * 3 + 2] = first;
    }
}
