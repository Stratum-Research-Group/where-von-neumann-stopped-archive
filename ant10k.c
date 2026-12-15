/* ant10k.c - Langton's ant: N runs, onset + prelude window stats.
   Rule: white -> turn right, flip black, step forward.
         black -> turn left,  flip white, step forward.
   Emits runs.csv (per run) and windows.csv (per 104-step window).
*/
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define HALF 1024
#define GX   (2*HALF+1)
#define W    104
#define PW   208
#define RING 600
#define NKEYS 2048
#define NWB  80
#define POSTW 12

static uint16_t *grid;
static uint16_t gen = 0;
static uint64_t sstate;

static inline uint64_t sm64(void){
  uint64_t z = (sstate += 0x9E3779B97F4A7C15ULL);
  z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
  z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
  return z ^ (z >> 31);
}

static int dx[4] = {0,1,0,-1};
static int dy[4] = {1,0,-1,0};

int main(int argc, char **argv){
  long nrun = argc > 1 ? atol(argv[1]) : 10000;
  long cap  = argc > 2 ? atol(argv[2]) : 20000000L;
  const char *ro = argc > 3 ? argv[3] : "runs.csv";
  const char *wo = argc > 4 ? argv[4] : "windows.csv";

  grid = calloc((size_t)GX*GX, sizeof(uint16_t));
  if(!grid){ fprintf(stderr,"alloc fail\n"); return 1; }
  FILE *fr = fopen(ro,"w");
  FILE *fw = fopen(wo,"w");
  if(!fr || !fw){ fprintf(stderr,"open fail\n"); return 1; }
  fprintf(fr,"run,seed,k,cells,onset,censored,escaped,steps\n");
  fprintf(fw,"run,w,offset,fresh,rep,n\n");

  static int cnt[NKEYS];
  static int ring[RING];
  static int px[PW], py[PW];
  static long wf[NWB], wr[NWB], wn[NWB], wk[NWB];

  for(long id = 0; id < nrun; id++){
    sstate = 0x5DEECE66DULL * (uint64_t)(id+1) + 0x9E3779B97F4A7C15ULL;
    sm64(); sm64();
    int k = 8 + (int)(sm64() % 25);
    long cells = 0;
    gen++;
    if(gen == 0){ memset(grid, 0, (size_t)GX*GX*sizeof(uint16_t)); gen = 1; }
    for(int i = -k; i <= k; i++)
      for(int j = -k; j <= k; j++)
        if(sm64() & 1ULL){ grid[(size_t)(i+HALF)*GX + (size_t)(j+HALF)] = gen; cells++; }

    memset(cnt, 0, sizeof(cnt));
    memset(ring, 0, sizeof(ring));
    for(int i = 0; i < NWB; i++){ wf[i]=0; wr[i]=0; wn[i]=0; wk[i]=-1; }

    int x=0, y=0, d=0, escaped=0, fill=0, rpos=0;
    long onset = -1, wfresh=0, wrep=0, wn_=0, post_end=-1;
    long t;

    for(t = 0; t < cap; t++){
      if(x < -HALF || x > HALF || y < -HALF || y > HALF){ escaped = 1; break; }
      size_t idx = (size_t)(x+HALF)*GX + (size_t)(y+HALF);

      int bits = 0, b = 0;
      for(int a = -1; a <= 1; a++){
        size_t row = (size_t)(x+a+HALF)*GX + (size_t)(y+HALF);
        for(int c = -1; c <= 1; c++, b++)
          if(grid[row + (size_t)c] == gen) bits |= (1 << b);
      }
      int key = d*512 + bits;
      int rep = cnt[key] > 0;
      cnt[key]++;
      if(fill == RING) cnt[ring[rpos]]--;
      else fill++;
      ring[rpos] = key;
      rpos = (rpos+1) % RING;

      int white = (grid[idx] != gen);
      if(white){ wfresh++; grid[idx] = gen; d = (d+1)&3; }
      else     {            grid[idx] = (uint16_t)(gen-1); d = (d+3)&3; }
      x += dx[d]; y += dy[d];
      wn_++; if(rep) wrep++;
      px[t % PW] = x; py[t % PW] = y;

      if((t % W) == W-1){
        long wi = t / W;
        int slot = (int)(wi % NWB);
        wf[slot] = wfresh; wr[slot] = wrep; wn[slot] = wn_; wk[slot] = wi;
        wfresh = wrep = wn_ = 0;

        if(onset < 0 && t+1 >= PW){
          int i0 = (int)((t-W+1) % PW);
          int i1 = (int)((t-2*W+1) % PW);
          int drx = px[i0]-px[i1], dry = py[i0]-py[i1];
          if(drx || dry){
            int ok = 1;
            for(int i = 0; i < W; i++){
              int a = (i0+i) % PW, c = (i1+i) % PW;
              if(px[a]-px[c] != drx || py[a]-py[c] != dry){ ok = 0; break; }
            }
            if(ok){ onset = t - W + 1; post_end = t + POSTW*W; }
          }
        }
        if(post_end >= 0 && t >= post_end) break;
      }
    }

    long steps = t + 1;
    fprintf(fr, "%ld,%llu,%d,%ld,%ld,%d,%d,%ld\n", id,
            (unsigned long long)sstate, k, cells, onset,
            (onset < 0 && !escaped) ? 1 : 0, escaped, steps);

    if(onset >= 0){
      long wend = (long)(t / W);
      long wbeg = onset/W - 48;
      for(long wi = wbeg; wi <= wend; wi++){
        int slot = (int)(wi % NWB);
        if(wk[slot] != wi) continue;
        fprintf(fw, "%ld,%ld,%ld,%ld,%ld,%ld\n", id, wi, wi*W - onset, wf[slot], wr[slot], wn[slot]);
      }
    }
    if((id+1) % 500 == 0) fprintf(stderr, "done %ld\n", id+1);
  }
  fclose(fr); fclose(fw);
  return 0;
}
