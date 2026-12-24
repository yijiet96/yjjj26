#!/bin/bash
# Re-run every Pine-versus-Python comparison after a script change. Four at a time (4 cores).
cd /tmp/claude-0/s/888549861290/scratchpad/pinework; mkdir -p rc; rm -f rc/*.log
P=intraday_momentum_v0.pine; S=swing_breakout_v0.pine
F='"執行方式":"固定價位（先掛單）"'; C='"執行方式":"每 30 分鐘檢查"'; V='"成交量":true'; D='"道氏大方向：只順著日線 20 日均線那一邊做":true'; K='"裸K：收在振幅的最強 25%":true'
SV='"成交量：突破那根要放量":false'; SD='"道氏大方向：只順著日線 20 日均線那一邊做":false'; SK='"裸K：突破那根要收在自己振幅的最強 25%":true'; SG='"手續費閘門：來回成本超過停損距離的幾 % 就不進場":1000'
job(){ local n=$1 pine=$2 bars=$3 sym=$4 tf=$5 inp=$6 ref=$7; shift 7; { node run_pine.mjs $pine $bars.json $sym $tf rc/$n.json "$inp" && python3 -I $ref $bars.json rc/$n.json "$@"; } > rc/$n.log 2>&1; }
export -f job; export P S F C V D K SV SD SK SG
{
printf '%s\0' "job fx_a \$P nq_a NQ 30 \"{\$F}\" ref_fixed.py NQ 30"
printf '%s\0' "job fx_b \$P nq_b NQ 30 \"{\$F}\" ref_fixed.py NQ 30"
printf '%s\0' "job ck_a \$P nq_a NQ 30 \"{\$C}\" ref_intraday.py NQ 30"
printf '%s\0' "job ck_b \$P nq_b NQ 30 \"{\$C}\" ref_intraday.py NQ 30"
printf '%s\0' "job fx_5m \$P nq_5m NQ 5 \"{\$F}\" ref_fixed.py NQ 5"
printf '%s\0' "job ck_5m \$P nq_5m NQ 5 \"{\$C}\" ref_intraday.py NQ 5"
printf '%s\0' "job fx_voldow \$P nq_b NQ 30 \"{\$F,\$V,\$D}\" ref_fixed.py NQ 30 '{\"vol\":true,\"dow\":true}'"
printf '%s\0' "job fx_candlelong \$P nq_a NQ 30 \"{\$F,\$K,\\\"方向\\\":\\\"只做多\\\"}\" ref_fixed.py NQ 30 '{\"candle\":true,\"side\":1}'"
printf '%s\0' "job ck_all3 \$P nq_b NQ 30 \"{\$C,\$V,\$D,\$K}\" ref_intraday.py NQ 30 '{\"vol\":true,\"dow\":true,\"candle\":true}'"
for b in tx_30m:30 tx_15m:15 tx_30m_day:30 tx_15m_day:15 tx_30m_oldgrid:30; do f=${b%:*}; t=${b#*:}
printf '%s\0' "job fx_$f \$P $f TX $t \"{\$F}\" ref_fixed.py TX $t"
printf '%s\0' "job ck_$f \$P $f TX $t \"{\$C}\" ref_intraday.py TX $t"; done
printf '%s\0' "job sw_btc2h \$S btc_2h BTC 120 \"{}\" ref_swing.py .1 120"
printf '%s\0' "job sw_eth4h \$S eth_4h ETH 240 \"{}\" ref_swing.py .01 240"
printf '%s\0' "job sw_btc15m \$S btc_15m BTC 15 \"{}\" ref_swing.py .1 15"
printf '%s\0' "job sw_eth2h_candle \$S eth_2h ETH 120 \"{\$SD,\$SK}\" ref_swing.py .01 120 '{\"dow\":false,\"can\":true}'"
printf '%s\0' "job sw_btc2h_none \$S btc_2h BTC 120 \"{\$SV,\$SD,\$SG}\" ref_swing.py .1 120 '{\"vol\":false,\"dow\":false,\"gate\":1000}'"
} | xargs -0 -P 4 -I{} bash -c '{}'
node run_pine.mjs $P nq_b.json NQ 30 rc/qty.json "{$F,\"部位大小\":\"依風險百分比\"}" > rc/qty.log 2>&1
echo finished; date -u
