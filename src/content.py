# Static tab content. {{fig:key|caption}} becomes an image figure; [[qk|label]] becomes a "Practice" link.
LESSONS = r'''
<div class="tx map"><h3>Lesson map</h3><p class="mut">Built from lectures 18–24 (boards and transcripts), the slides (Lectures 8 and 9), HW5, ADS Assignment 4 and two previous finals. Each lesson ends with links to the matching practice questions.</p>
<div class="tip"><b>The final, in the professor's words (end of Lecture 24):</b> six questions in the full two hours, on everything after Midterm 2, but you need to know the MOSFET well.
<ul><li><b>Two short CMOS questions, 10 marks each:</b> one <i>analysis</i> (given a circuit, find $Y$ from the PUN or PDN) and one <i>synthesis</i> (given an expression, design the circuit).</li>
<li><b>Two short amplifier questions.</b> In Lecture 22 he said "one or two questions, 50 marks" will come from the amplifier chapter: analysis of CS, CG and CD (all four parameters) <b>and design</b> of CS, CG or CD.</li>
<li><b>One long amplifier problem</b> (about 30 minutes; a classmate's notes from class say "big 30% questions are from this chapter"): derive $R_{in}$, $A_v$, $R_o$, $A_i$, then calculate them. It can be <b>common source, common gate or common drain</b>.</li>
<li><b>One long digital question</b> on the CMOS inverter: "I will give you different inputs and I'll ask you to produce the outputs".</li></ul></div>
<div class="toc"><div><b>Part A · Biasing</b><a href="#L1">1 DC analysis recap</a><a href="#L2">2 Gate tied to drain, current sources</a><a href="#L3">3 Current mirror</a></div>
<div><b>Part B · Amplifiers</b><a href="#L4">4 VTC and the Q-point</a><a href="#L5">5 Small-signal: gm and ro</a><a href="#L6">6 π and T models</a><a href="#L7">7 Amplifier parameters</a><a href="#L8">8 Common-source amplifier</a><a href="#L9">9 RS, CG and CD</a><a href="#L10">10 Amplifier design</a></div>
<div><b>Part C · CMOS logic</b><a href="#L11">11 MOSFET as a switch</a><a href="#L12">12 PUN and PDN</a><a href="#L13">13 Synthesis and analysis</a></div>
<div><b>Part D · CMOS inverter</b><a href="#L14">14 Operation and VTC regions</a><a href="#L15">15 Transition voltage Vit</a><a href="#L16">16 Noise margins</a><a href="#L17">17 Power dissipation</a><a href="#L18">18 Exam checklist</a></div></div></div>

<h2 class="part">Part A · MOSFET biasing</h2>
<section class="ls" id="L1"><h2>1. DC analysis recap</h2><div class="tx">
<ul><li>Saturation ($v_{DS}\ge V_{OV}$): $i_D=\tfrac12k_n'\tfrac WL V_{OV}^2$, with $V_{OV}=V_{GS}-V_t$.</li>
<li>Triode ($v_{DS}\lt V_{OV}$): $i_D=k_n'\tfrac WL\left[V_{OV}v_{DS}-\tfrac12v_{DS}^2\right]$.</li>
<li>Method: assume saturation, write the device equation and the KVL loop, solve the quadratic, keep the root with $V_{GS}>V_t$, then check $V_{DS}\ge V_{OV}$.</li>
<li>The gate draws no current, so a divider sets $V_G=V_{DD}\frac{R_{G2}}{R_{G1}+R_{G2}}$ exactly.</li></ul>
<p class="tip">The professor said the final covers the material after Midterm 2, and these biasing circuits were Midterm 2 material (the midterm site covers them in depth). Here they matter as step 1 of every amplifier question: you need $I_D$ and $V_{OV}$ to get $g_m$.</p></div></section>

<section class="ls" id="L2"><h2>2. Gate tied to drain, and current-source bias</h2><div class="tx">
<ul><li><b>G tied to D</b>: $V_{DS}=V_{GS}>V_{OV}$, so the transistor is always in saturation when it conducts. Solve one quadratic.</li>
<li><b>Current-source bias</b>: the source fixes $I_D$, so $V_{GS}=\sqrt{2I_D/k_n}+V_t$ directly, no quadratic.</li></ul>
{{fig:b_diode|Class example: G tied to D (Rec 18)}}{{fig:b_cs|Class example: 2 mA current source (Rec 18)}}
<p class="pq">Practice: [[b1|Gate tied to drain]] [[b2|Current-source bias]]</p></div></section>

<section class="ls" id="L3"><h2>3. Current mirror</h2><div class="tx">
<ul><li>$Q_1$ is diode-connected and carries $I_{ref}$; $Q_2$ shares its $V_{GS}$.</li>
<li>Same $V_{GS}$ means the currents scale with $W/L$: $I_2=I_1\frac{(W/L)_2}{(W/L)_1}$.</li>
<li>One reference can feed many outputs: $I_n=I_r\frac{(W/L)_n}{(W/L)_r}$. Each output must stay in saturation.</li></ul>
{{fig:b_mir|Current mirror (Rec 18)}}{{fig:b_multi|Multiple current-source circuit (Rec 18)}}
<p class="pq">Practice: [[b3|Current mirror]]</p></div></section>

<h2 class="part">Part B · MOSFET amplifiers</h2>
<section class="ls" id="L4"><h2>4. Voltage transfer characteristic and the Q-point</h2><div class="tx">
<ul><li>CS stage: $v_O=V_{DD}-R_D\,\tfrac12k_n(v_{GS}-V_t)^2$.</li>
<li>Three regions: cutoff ($v_{GS}\lt V_t$, $v_O=V_{DD}$), saturation (steep segment A–B), triode (beyond B).</li>
<li><b>Why bias?</b> A 5 mV signal on its own never reaches $V_t\approx0.8$ V, so the transistor stays off. Adding DC (biasing) lifts the gate above $V_t$ so the transistor is on for the whole cycle.</li>
<li>Amplification uses the steep segment: bias at Q in the middle of A–B, then add a small signal. The slope at Q is the gain.</li>
<li>Too large a signal, or Q too close to A or B, and the output clips.</li>
<li>Notation: $I_D$ (DC), $i_d$ (ac), $i_D=I_D+i_d$ (total).</li></ul>
{{fig:vtc|NMOS amplifier and its VTC (slide 4)}}{{fig:ssq|Small signal riding on the bias point (slide 7)}}
<p class="pq">Practice: [[a1|Why biasing? 5 mV into the gate]]</p></div></section>

<section class="ls" id="L5"><h2>5. Small-signal parameters: gm and ro</h2><div class="tx">
<ul><li>Expand $i_D$ around Q and drop $v_{gs}^2$ (valid for $v_{gs}\ll2V_{OV}$): $i_d=g_mv_{gs}$.</li>
<li>$g_m=k_n'\frac WL V_{OV}=\sqrt{2k_n'\frac WL I_D}=\dfrac{2I_D}{V_{OV}}$. Pick the form that uses what you know.</li>
<li>Channel-length modulation: $r_o=\dfrac1{\lambda I_D}=\dfrac{|V_A|}{I_D}$, with $V_A=1/\lambda$. $\lambda=0$ means $r_o=\infty$.</li></ul>
{{fig:early|Early voltage and ro (slide 17)}}
<p class="pq">Practice: [[a2|Deriving gm]] [[p1|Exam 1 Q1 table]] [[h39|HW 6.39]]</p></div></section>

<section class="ls" id="L6"><h2>6. π-model and T-model</h2><div class="tx">
<ul><li><b>π-model</b>: open circuit at the gate, $g_mv_{gs}$ from drain to source, $r_o$ in parallel. Best when the source is grounded (CS).</li>
<li><b>T-model</b>: $1/g_m$ between gate node and source, the same current $i$ flows out of the drain, gate current is still 0. Best when there is a resistor in the source (CS with $R_S$, CG, CD).</li>
<li>Both are on the equation sheet.</li></ul>
{{fig:pi|π-model without and with ro (slide 16)}}{{fig:tm|T-model with ro (slide 19)}}</div></section>

<section class="ls" id="L7"><h2>7. Amplifier parameters and the ac procedure</h2><div class="tx">
<ol><li><b>$R_{in}$</b>: resistance seen by the source.</li><li><b>$A_v=v_o/v_{sig}$</b>: voltage gain.</li><li><b>$R_o$</b>: resistance seen by the load with $v_{sig}=0$.</li><li><b>$A_i=i_L/i_{sig}$</b>: current gain.</li></ol>
<p><b>ac analysis, in order:</b></p>
<ol><li>Find the Q-point (DC) and from it $g_m$ and $r_o$.</li><li>Kill all DC sources (voltage source → short to ground, current source → open). This is superposition: DC and ac are analysed separately.</li><li>Short-circuit the capacitors ($X_C=1/\omega C\approx0$).</li><li>Replace the MOSFET with its small-signal model.</li><li>Redraw the ac circuit.</li><li>Derive, then calculate, $R_{in}$, $A_v$, $R_o$, $A_i$.</li></ol>
{{fig:cfg|The three MOSFET configurations (slide 22)}}</div></section>

<section class="ls" id="L8"><h2>8. Common-source amplifier</h2><div class="tx">
<table class="mini"><tr><th>Part</th><th>Role (from the board)</th></tr><tr><td>$R_{G1},R_{G2}$</td><td>Switch the MOSFET on, set the DC bias (Q-point)</td></tr><tr><td>$R_S$</td><td>Q-point stability</td></tr><tr><td>$R_D$</td><td>Converts current into voltage</td></tr><tr><td>$C_{C1}$</td><td>Stops DC at the input</td></tr><tr><td>$C_{C2}$</td><td>Stops DC reaching the load</td></tr><tr><td>$C_S$</td><td>Enables a higher voltage gain</td></tr></table>
{{fig:cs|CS amplifier (slide 33)}}{{fig:csac|Its ac equivalent with the π-model (slide 38)}}
<div class="res"><p>$R_{in}=R_{G1}\parallel R_{G2}$</p><p>$A_v=-g_m(r_o\parallel R_D\parallel R_L)\dfrac{R_{in}}{R_{in}+R_{sig}}$</p><p>$R_o=r_o\parallel R_D$</p><p>$A_i=A_v\dfrac{R_{sig}+R_{in}}{R_L}=-g_m(r_o\parallel R_D\parallel R_L)\dfrac{R_{in}}{R_L}$</p></div>
<p class="tip">These are <b>not</b> on the equation sheet. Exam Q4 asks you to derive them, so practise the derivation, not just the result.</p>
<p class="pq">Practice: [[a3|Roles]] [[a4|Derivation]] [[a5|Bypassed RS]] [[a6|Numeric example]] [[h27|HW 6.27]]</p></div></section>

<section class="ls" id="L9"><h2>9. Source resistor, common gate, common drain</h2><div class="tx">
<table class="mini"><tr><th></th><th>$R_{in}$</th><th>$v_o/v_i$</th><th>$R_o$</th><th>Use</th></tr>
<tr><td>CS</td><td>$\infty$ ($R_G$)</td><td>$-g_m(R_D\|R_L)$</td><td>$R_D$</td><td>Main gain stage</td></tr>
<tr><td>CS + $R_s$</td><td>$\infty$ ($R_G$)</td><td>$-\dfrac{g_m(R_D\|R_L)}{1+g_mR_s}$</td><td>$R_D$</td><td>Stable but less gain</td></tr>
<tr><td>CG</td><td>$1/g_m$</td><td>$+g_m(R_D\|R_L)$</td><td>$R_D$</td><td>Low-$R_{in}$ input</td></tr>
<tr><td>CD</td><td>$\infty$ ($R_G$)</td><td>$\dfrac{R_L}{R_L+1/g_m}\lesssim1$</td><td>$1/g_m$</td><td>Buffer</td></tr></table>
<p><b>What makes them "common":</b> the terminal shared by the input and the output, held at ac ground. CS: source common (input gate, output drain). CG: gate common (input source, output drain). CD: drain common (input gate, output source). The class notes stress this ("learn/understand").</p>
<p class="mut">$r_o$ neglected. Multiply by $\frac{R_{in}}{R_{in}+R_{sig}}$ for the overall gain $v_o/v_{sig}$. With the class bias circuits: CG has $R_{in}=R_S\|\frac1{g_m}$; CD has $R_L\to R_S\|R_L$ and $R_o=R_S\|\frac1{g_m}$.</p>
<p class="tip">The professor set CG and CD as take-home problems and said the final's long amplifier problem "can be common source, common gate or common drain". The practice tab has full $R_{in}$, $A_v$, $R_o$, $A_i$ derivations for both class circuits.</p>
{{fig:csrs|CS with source resistance, T-model (slide 26)}}{{fig:cg|Common gate (slide 28)}}{{fig:cd|Common drain / source follower (slide 30)}}
<p class="pq">Practice: [[a8|What is "common"?]] [[s1|CS with RS]] [[h25|HW 6.25]] [[s2|Common gate]] [[h82|HW 6.82]] [[s3|Common drain]] [[e2|Exam 2 Q2]] [[e5|Exam 2 Q5]]</p></div></section>

<section class="ls" id="L10"><h2>10. Amplifier design</h2><div class="tx">
<ol><li>Approximate the gain: with $r_o=\infty$, $R_L\gg R_D$, $R_{in}\gg R_{sig}$: $A_v\approx-g_mR_D$. A single MOSFET stage usually gives a gain below about 15; more needs two cascaded stages.</li>
<li>Choose the voltage split. Class: $V_{RD}=V_{DS}=V_{RS}=V_{DD}/3$. Exam: $V_{DS}$ given, split the rest equally.</li>
<li>$I_D=V_{RD}/R_D$ and $g_m=\sqrt{2k_nI_D}$; put both into $|A_v|=g_mR_D$ and solve for $R_D$.</li>
<li>$R_S=V_{RS}/I_D$; $V_{GS}=\sqrt{2I_D/k_n}+V_t$; $V_G=V_{GS}+V_S$.</li>
<li>Choose $R_{G1}+R_{G2}$ in the MΩ range (keeps $R_{in}\gg R_{sig}$) and split it to get $V_G$.</li></ol>
<p class="tip"><b>From Lecture 22:</b> the 5/5/5 split is only a starting point. Any $V_{DS}$ that keeps the transistor in saturation is fine (6 V or 7 V: "be my guest"); then check the gain. $R_{G1}+R_{G2}$ can be any MΩ value: they set $R_{in}$, which must be $\gg R_{sig}$, and GΩ resistors are hard to buy. If $\lambda$ is not given, take $\lambda=0$. You may be asked to design CS, CG or CD.</p>
<p class="tip">Why $R_S$? $V_t$, $C_{ox}$ and $W/L$ vary between devices and with temperature (slide 35). A fixed $V_{GS}$ gives a different $I_D$ for each device; $R_S$ adds negative feedback that holds $I_D$ steady.</p>
<p class="pq">Practice: [[a7|Design for −10]] [[p4|Exam 1 Q4 design]] [[h91|HW 6.91]] [[x1|Extra: CG design]] [[x2|Extra: CD design]]</p></div></section>

<h2 class="part">Part C · CMOS logic circuits</h2>
<section class="ls" id="L11"><h2>11. The MOSFET as a switch</h2><div class="tx">
<ul><li>NMOS: gate high ($V_{DD}$, logic 1) → closed switch ($R_{on}$); gate low → open.</li>
<li>PMOS: gate low → closed; gate high → open. The bubble on the gate means "active low".</li>
<li>Resistor-load NMOS gates: parallel NMOS = NOR, series NMOS = NAND. The output is low whenever a path to ground exists.</li>
<li><b>Why CMOS?</b> A resistor-load gate draws current (and burns power) whenever its output is low. In CMOS one network is always open, so under static conditions no current flows for either output: logic with no static power, which is why phones last a day on a charge (Lecture 22).</li></ul>
{{fig:c_res|Resistor-load gates with truth tables (Rec 22)}}
<p class="pq">Practice: [[c1|Resistor-load gates]]</p></div></section>

<section class="ls" id="L12"><h2>12. Pull-up and pull-down networks</h2><div class="tx">
<ul><li>"Pull down" means the network pulls the output down to ground; "pull up" pulls it up to the supply. It is not about where they are drawn.</li>
<li><b>PDN</b> (NMOS, to ground) realises $\overline Y$ in the true inputs: series = AND, parallel = OR.</li>
<li><b>PUN</b> (PMOS, to $V_{DD}$) realises $Y$ in the complemented inputs: series = AND, parallel = OR of $\bar A,\bar B,\dots$</li>
<li>PUN and PDN are duals: swap series ↔ parallel. Exactly one of them conducts for every input, so there is no static current.</li>
<li>An $n$-input gate needs $2n$ transistors.</li>
<li>Quick rule for writing the output: for the <b>PDN</b>, put the bar over the <b>whole</b> expression ($Y=\overline{A+B}$); for the <b>PUN</b>, put the bar over <b>each letter</b> ($Y=\bar A\cdot\bar B$).</li></ul>
{{fig:pdn|PDN examples (slide 10)}}{{fig:pun|PUN examples (slide 11)}}{{fig:nor|CMOS NOR (slide 13)}}{{fig:nand|CMOS NAND (slide 14)}}
<p class="pq">Practice: [[c2|NOR]] [[c3|NAND]]</p></div></section>

<section class="ls" id="L13"><h2>13. Synthesis and analysis recipes</h2><div class="tx">
<p><b>Design (synthesis)</b>, given $Y=\overline{f}$:</p>
<ol><li>PDN from $\overline Y=f$: AND → series NMOS, OR → parallel NMOS.</li><li>De Morgan to get $Y$ in complemented inputs.</li><li>PUN: the same expression with PMOS, or simply the dual of the PDN.</li></ol>
<p><b>Analysis</b>, given the circuit:</p>
<ol><li>Read the PDN: series = AND, parallel = OR, gives $\overline Y$.</li><li>Complement to get $Y$.</li><li>Check against the PUN read with complemented inputs.</li></ol>
{{fig:cx|$Y=\overline{A(B+CD)}$: class example, slide 15 and previous exam Q2}}
<p class="pq">Practice: [[p2|Exam 1 Q2]] [[e3|Exam 2 Q3]] [[e4|Exam 2 Q4]] [[c4|NOT(A+B(C+D))]] [[c5|NOT(A(B+C))]] [[c6|PUN A·(B‖C‖D)]] [[c7|ĀB̄+C̄D̄Ē]] [[c8|XOR]] [[p3|Exam 1 Q3]]</p></div></section>

<h2 class="part">Part D · The CMOS inverter</h2>
<section class="ls" id="L14"><h2>14. Operation and the five regions</h2><div class="tx">
<table class="mini"><tr><th>Region</th><th>$v_I$</th><th>NMOS</th><th>PMOS</th><th>$v_O$</th></tr>
<tr><td>①</td><td>$0\le v_I\lt V_{tn}$</td><td>off</td><td>triode</td><td>$V_{DD}$</td></tr>
<tr><td>③</td><td>$V_{tn}\lt v_I\lt V_{it}$</td><td>sat</td><td>triode</td><td>solve $i_{DN}=i_{DP}$</td></tr>
<tr><td>④</td><td>$v_I=V_{it}$</td><td>sat</td><td>sat</td><td>vertical segment</td></tr>
<tr><td>⑤</td><td>$V_{it}\lt v_I\lt V_{DD}-|V_{tp}|$</td><td>triode</td><td>sat</td><td>solve $i_{DN}=i_{DP}$</td></tr>
<tr><td>②</td><td>$v_I\ge V_{DD}-|V_{tp}|$</td><td>triode</td><td>off</td><td>0</td></tr></table>
<ul><li>Use $V_{GSn}=v_I$, $V_{SGp}=V_{DD}-v_I$, $V_{DSn}=v_O$, $V_{SDp}=V_{DD}-v_O$.</li>
<li>Picking the root: in region ③ (input just above $V_{tn}$) the output is still close to $V_{DD}$; in region ⑤ it is close to 0. Keep the root that also satisfies the triode condition.</li>
<li>At either end the current is zero: $V_{OH}=V_{DD}$, $V_{OL}=0$, rail to rail.</li>
<li>Output resistance: $r_{DSN}=1/[k_n(V_{DD}-V_{tn})]$ when low, $r_{DSP}=1/[k_p(V_{DD}-|V_{tp}|)]$ when high.</li></ul>
{{fig:inv|The CMOS inverter (slide 22)}}{{fig:invvtc|VTC with the regions (slide 25)}}{{fig:invlo|vI low (slide 23)}}{{fig:invhi|vI high (slide 24)}}</div></section>

<section class="ls" id="L15"><h2>15. Transition voltage Vit</h2><div class="tx">
<p>Both transistors are saturated: $\tfrac12k_n(V_{it}-V_{tn})^2=\tfrac12k_p(V_{DD}-V_{it}-|V_{tp}|)^2$. Take the square root and solve:</p>
<div class="res"><p>$V_{it}=\dfrac{V_{DD}-|V_{tp}|+r\,V_{tn}}{1+r},\quad r=\sqrt{\dfrac{k_n}{k_p}}=\sqrt{\dfrac{k_n'(W/L)_n}{k_p'(W/L)_p}}$</p></div>
<ul><li>Matched and symmetric: $V_{it}=V_{DD}/2$.</li><li>Stronger NMOS ($r>1$): $V_{it}$ moves down. Stronger PMOS: up.</li><li>The vertical segment runs from $v_O=V_{it}+|V_{tp}|$ down to $v_O=V_{it}-V_{tn}$.</li></ul>
<p class="tip">$V_{it}$ is <b>not</b> on the equation sheet; exam Q5(D) asks you to derive it.</p>
<p class="pq">Practice: [[i2|Derive Vit]] [[i1|Class example, 5 V]]</p></div></section>

<section class="ls" id="L16"><h2>16. Noise margins</h2><div class="tx">
<ul><li>$V_{IL}$ and $V_{IH}$ are the inputs where the VTC slope is $-1$.</li>
<li>Matched devices: $V_{IL}=\tfrac18(3V_{DD}+2V_t)$, $V_{IH}=\tfrac18(5V_{DD}-2V_t)$ (on the equation sheet).</li>
<li>$NM_L=V_{IL}-V_{OL}=V_{IL}$, $NM_H=V_{OH}-V_{IH}=V_{DD}-V_{IH}$, equal for matched devices: $\tfrac18(3V_{DD}+2V_t)$.</li>
<li>As explained in class: keep the input below $V_{IL}$ (reads as 0) or above $V_{IH}$ (reads as 1). Between them is the "dangerous" transition region, where noise can flip the output.</li></ul>
{{fig:nm|VTC and noise margins (slide 27)}}
<p class="pq">Practice: [[i1|5 V example]] [[p5|Exam 1 Q5]] [[e6|Exam 2 Q6]]</p></div></section>

<section class="ls" id="L17"><h2>17. Power dissipation</h2><div class="tx">
<ul><li>Static power ≈ 0: at steady state one transistor is always off.</li>
<li>Dynamic power: each cycle $C_L$ charges to $V_{DD}$ and discharges. $P=C_LfV_{DD}^2$ (on the equation sheet).</li>
<li>$C_L=C_{GD1}+C_{GD2}+C_{DB1}+C_{DB2}+C_{G3}+C_{G4}+C_W$: the inverter's own drains, the next gate's inputs and the wire.</li>
<li>A small extra short-circuit current flows while $V_{tn}\lt v_I\lt V_{DD}-|V_{tp}|$ (both on). Slow input edges make it bigger.</li>
<li>Lower $V_{DD}$ is the strongest lever because of the square: going from 10 V to 1 V cuts the power 100 times. The cost is noise: a lower $V_{DD}$ shrinks the noise margins.</li>
<li>Higher $f$ is why modern gigahertz processors need heat sinks, fans or liquid cooling.</li></ul>
{{fig:pwr|Power dissipation (slide 28)}}
<p class="pq">Practice: [[i3|CMOS vs NMOS power]]</p></div></section>

<section class="ls" id="L18"><h2>18. Exam checklist</h2><div class="tx">
<p><b>Format the professor announced:</b> six questions, two hours: two short CMOS (analysis 10 marks, synthesis 10 marks), two short amplifier, one long amplifier (CS, CG or CD), one long CMOS inverter.</p>
<p><b>Previous final 1</b> had five: Q1 $g_m$/$r_o$ table (10%), Q2 read a CMOS circuit (10%), Q3 design a CMOS gate (10%), Q4 CS amplifier ac + derive + design (40%), Q5 CMOS inverter (30%).</p>
<p><b>Previous final 2</b> had six, the announced format: Q1 the same $g_m$/$r_o$ table, Q2 source follower $R_{in}$ and $R_o$, Q3 read a CMOS circuit, Q4 design a CMOS gate, Q5 CS amplifier with an unbypassed $R_S$ (derive, calculate, increase the gain), Q6 CMOS inverter with currents and power.</p>
<ul class="chk"><li>Q-point first, then $g_m$, $r_o$. Check saturation.</li><li>Draw the ac circuit: ground $V_{DD}$, short capacitors, π- or T-model.</li><li>Derive $R_{in}$, $A_v$, $R_o$, $A_i$ for <b>CS, CG and CD</b> with every step shown; $R_o$ without $R_L$.</li><li>State design assumptions (voltage split, $R_{G1}+R_{G2}$, $\lambda=0$ if not given) and give <b>every</b> resistor, including $R_S$. Design can be asked for CS, CG or CD.</li><li>CMOS analysis: read the PDN or PUN and write $Y$. No truth table needed.</li><li>CMOS synthesis: PDN from $\overline Y$, PUN as its dual, label every gate.</li><li>Inverter: for each input, say which region each transistor is in, write $i_{DN}=i_{DP}$, reject the root that breaks the assumption, and be ready to sketch the VTC with $V_{it}$ and the segment edges.</li><li>Finish noise-margin questions with $NM_L$ and $NM_H$, not just $V_{IL}$, $V_{IH}$.</li><li>Units: mA, kΩ, V together; mA/V for $g_m$.</li></ul></div></section>
'''

SUMMARY = r'''
<p class="lead">Every examinable topic on one page. Read the bold line first, then the bullets. Final format: two short CMOS (analysis + synthesis), two short amplifier, one long amplifier (CS, CG or CD), one long CMOS inverter.</p>
<h2 class="sh">Biasing and amplifiers</h2>
<div class="sum">
<div class="sc"><h3>1 · Biasing</h3><p class="key">Assume saturation, solve device + KVL, keep $V_{GS}>V_t$, check $V_{DS}\ge V_{OV}$.</p><ul><li>G tied to D: always saturated.</li><li>Current source fixes $I_D$.</li><li>Mirror: $I_2=I_1\frac{(W/L)_2}{(W/L)_1}$.</li></ul></div>
<div class="sc"><h3>2 · VTC and Q-point</h3><p class="key">Bias in the middle of the steep segment A–B; the slope at Q is the gain.</p><ul><li>Cutoff → saturation (amplifier) → triode.</li><li>Too big a signal clips the output.</li></ul></div>
<div class="sc"><h3>3 · Small-signal</h3><p class="key">$i_d=g_mv_{gs}$ when $v_{gs}\ll2V_{OV}$.</p><ul><li>$g_m=k_nV_{OV}=\sqrt{2k_nI_D}=2I_D/V_{OV}$</li><li>$r_o=1/(\lambda I_D)=V_A/I_D$</li><li>π-model for CS, T-model when the source has a resistor.</li></ul></div>
<div class="sc"><h3>4 · CS amplifier</h3><p class="key">$A_v=-g_m(r_o\|R_D\|R_L)\frac{R_{in}}{R_{in}+R_{sig}}$</p><ul><li>$R_{in}=R_{G1}\|R_{G2}$, $R_o=r_o\|R_D$</li><li>$A_i=-g_m(r_o\|R_D\|R_L)\frac{R_{in}}{R_L}$</li><li>Bypassed $R_S$ vanishes in ac.</li></ul></div>
<div class="sc"><h3>5 · CS+RS, CG, CD</h3><p class="key">$R_s$ divides the gain by $(1+g_mR_s)$; CG: $R_{in}=R_S\|1/g_m$; CD: gain ≈ 1, $R_o=R_S\|1/g_m$.</p><ul><li>CG is non-inverting.</li><li>CD is the buffer.</li><li>The long final problem can be any of CS, CG, CD.</li></ul></div>
<div class="sc"><h3>6 · Design</h3><p class="key">$|A_v|\approx g_mR_D$ with $g_m=\sqrt{2k_nV_{RD}/R_D}$ → solve for $R_D$.</p><ul><li>Split the supply, then $R_S$, $V_{GS}$, $V_G$.</li><li>$R_{G1}+R_{G2}$ in MΩ.</li></ul></div>
</div>
<h2 class="sh">CMOS</h2>
<div class="sum">
<div class="sc"><h3>7 · Switch model</h3><p class="key">NMOS on when gate = 1, PMOS on when gate = 0.</p><ul><li>Resistor load: parallel = NOR, series = NAND.</li></ul></div>
<div class="sc"><h3>8 · PUN / PDN</h3><p class="key">PDN builds $\overline Y$ with NMOS; PUN builds $Y$ with PMOS; they are duals.</p><ul><li>Series = AND, parallel = OR.</li><li>$2n$ transistors.</li></ul></div>
<div class="sc"><h3>9 · Reading a circuit</h3><p class="key">PDN → $\overline Y$ → complement → $Y$; check with the PUN.</p><ul><li>Exam Q2 = $\overline{A(B+CD)}$.</li></ul></div>
<div class="sc"><h3>10 · Inverter regions</h3><p class="key">Off/triode, sat/triode, sat/sat, triode/sat, triode/off.</p><ul><li>$V_{OH}=V_{DD}$, $V_{OL}=0$, no static current.</li><li>Write $i_{DN}=i_{DP}$ with the right forms.</li></ul></div>
<div class="sc"><h3>11 · Vit and noise margins</h3><p class="key">$V_{it}=\frac{V_{DD}-|V_{tp}|+rV_{tn}}{1+r}$, $r=\sqrt{k_n/k_p}$</p><ul><li>$V_{IL}=\frac18(3V_{DD}+2V_t)$, $V_{IH}=\frac18(5V_{DD}-2V_t)$</li><li>$NM_L=V_{IL}$, $NM_H=V_{DD}-V_{IH}$</li></ul></div>
<div class="sc"><h3>12 · Power</h3><p class="key">$P=C_LfV_{DD}^2$; static ≈ 0.</p><ul><li>Plus short-circuit current during edges.</li><li>Resistor-load NMOS wastes static power.</li></ul></div>
</div>
'''

CHEAT = r'''
<div class="cshead"><p class="lead">Every formula and rule on one sheet. The amber box lists what is <b>not</b> on the exam's equation sheet.</p><button class="pbtn" onclick="window.print()">Print cheat sheet</button></div>
<div class="cs">
<section class="nos"><h3>Not on the equation sheet: know these</h3>
<p>$R_{in}=R_{G1}\|R_{G2}$ · $R_o=r_o\|R_D$</p><p>$A_v=-g_m(r_o\|R_D\|R_L)\dfrac{R_{in}}{R_{in}+R_{sig}}$</p><p>$A_i=A_v\dfrac{R_{sig}+R_{in}}{R_L}$</p>
<p>$V_{it}=\dfrac{V_{DD}-|V_{tp}|+rV_{tn}}{1+r}$, $r=\sqrt{k_n/k_p}$</p><p>$NM_L=V_{IL}-V_{OL}$, $NM_H=V_{OH}-V_{IH}$</p><p>$V_A=1/\lambda$, $r_o=V_A/I_D$</p></section>
<section><h3>MOSFET (given)</h3><p>$V_{OV}=V_{GS}-V_t$</p><p>Sat: $i_D=\tfrac12k_n'\tfrac WL V_{OV}^2$</p><p>Triode: $i_D=k_n'\tfrac WL[V_{OV}v_{DS}-\tfrac12v_{DS}^2]$</p><p>$r_o=\dfrac1{\lambda I_D}$</p><p>$g_m=k_n'\tfrac WL V_{OV}=\sqrt{2k_n'\tfrac WL I_D}=\dfrac{2I_D}{V_{OV}}$</p></section>
<section><h3>Biasing</h3><p>$V_G=V_{DD}\frac{R_{G2}}{R_{G1}+R_{G2}}$, $V_{GS}=V_G-I_DR_S$</p><p>$V_{GS}=\sqrt{2I_D/k_n}+V_t$</p><p>Sat check: $V_{DS}\ge V_{OV}$</p><p>Mirror: $I_2=I_1\frac{(W/L)_2}{(W/L)_1}$</p></section>
<section><h3>ac procedure</h3><p>Q-point → $g_m$, $r_o$ → ground DC sources → short C → model → redraw → derive.</p><p>$R_o$: set $v_{sig}=0$, look back from the load.</p></section>
<section><h3>Configurations ($r_o=\infty$)</h3><table class="mini"><tr><th></th><th>$R_{in}$</th><th>$v_o/v_i$</th><th>$R_o$</th></tr><tr><td>CS</td><td>$R_G$</td><td>$-g_mR_D'$</td><td>$R_D$</td></tr><tr><td>CS+$R_s$</td><td>$R_G$</td><td>$\frac{-g_mR_D'}{1+g_mR_s}$</td><td>$R_D$</td></tr><tr><td>CG</td><td>$1/g_m$</td><td>$g_mR_D'$</td><td>$R_D$</td></tr><tr><td>CD</td><td>$R_G$</td><td>$\frac{R_L}{R_L+1/g_m}$</td><td>$1/g_m$</td></tr></table><p class="sm">$R_D'=R_D\|R_L$</p></section>
<section><h3>Design</h3><p>$A_v\approx-g_mR_D$; $I_D=V_{RD}/R_D$</p><p>$|A_v|^2=2k_nV_{RD}R_D$ → $R_D$</p><p>$R_S=V_{RS}/I_D$, $V_G=V_{GS}+V_S$</p></section>
<section><h3>CMOS logic</h3><p>PDN (NMOS): $\overline Y$, true inputs</p><p>PUN (PMOS): $Y$, complemented inputs</p><p>Series = AND, parallel = OR; PUN = dual of PDN</p><p>$\overline{A+B}=\bar A\bar B$, $\overline{AB}=\bar A+\bar B$</p></section>
<section><h3>Inverter</h3><p>$V_{GSn}=v_I$, $V_{SGp}=V_{DD}-v_I$, $V_{SDp}=V_{DD}-v_O$</p><p>$V_{IL}=\tfrac18(3V_{DD}+2V_t)$, $V_{IH}=\tfrac18(5V_{DD}-2V_t)$</p><p>Vertical segment: $v_O$ from $V_{it}+|V_{tp}|$ to $V_{it}-V_{tn}$</p><p>$r_{DSN}=\frac1{k_n(V_{DD}-V_{tn})}$, $r_{DSP}=\frac1{k_p(V_{DD}-|V_{tp}|)}$</p></section>
<section><h3>Power</h3><p>$P=C_LfV_{DD}^2$</p><p>$C_L=C_{GD1}+C_{GD2}+C_{DB1}+C_{DB2}+C_{G3}+C_{G4}+C_W$</p></section>
</div>
'''

EQ = r'''<section class="eqs"><div class="eqr">$V_{OV}=V_{GS}-V_t$</div>
<div class="eqr">In the saturation mode, $i_D=\frac12k_n'\left(\frac WL\right)(V_{OV})^2$</div>
<div class="eqr">In the triode mode, $i_D=k_n'\left(\frac WL\right)\left[(V_{OV})v_{DS}-\frac12v_{DS}^2\right]$</div>
<p class="eqp">Small signal equivalent circuit,</p><img class="eqi" src="{{src:eq_pi}}" alt="Π-Model"><img class="eqi" src="{{src:eq_t}}" alt="T-Model">
<div class="eqr">$r_o=\dfrac{1}{\lambda\,I_D}$</div>
<div class="eqr">$g_m=k_n'\left(\dfrac WL\right)(V_{OV})=\sqrt{2k_n'\left(\dfrac WL\right)I_D}=\dfrac{2I_D}{(V_{OV})}$</div></section>
<section class="eqs"><h4 class="eqt">CMOS Inverter</h4><div class="eqinv"><div><div class="eqr">$V_{IL}=\dfrac18(3V_{DD}+2V_t)$</div><div class="eqr">$V_{IH}=\dfrac18(5V_{DD}-2V_t)$</div><div class="eqr">$P=C_LfV_{DD}^2$</div></div><img class="eqi" src="{{src:eq_inv}}" alt="CMOS inverter"></div></section>'''
