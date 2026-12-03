# Practice questions for the ELE 241 final study site.
# part: 'a' = biasing & amplifiers, 'c' = CMOS
# src: class | slides | hw | prev
Q = []
def q(**k): Q.append(k)

# ---------------- PART A · BIASING ----------------
q(k='b1', t='Gate tied to drain', part='a', src='class', ref='Rec 18 · 8:10', tags=['Biasing'], img=['b_diode'],
  q=r'''NMOS with its gate tied to its drain, drain at 5 V, a 10 kΩ source resistor to ground. $V_t=0.8$ V, $k_n'(W/L)=0.1$ mA/V². Find the Q-point.''',
  steps=[r'''G tied to D means $V_{DS}=V_{GS}$, so $V_{DS}>V_{OV}$ always: the transistor is in <b>saturation</b> whenever it conducts.''',
         r'''Device equation: $I_D=\tfrac12(0.1\text{m})(V_{GS}-0.8)^2$ … (1)''',
         r'''Loop equation: $5=V_{GS}+10\text{k}\cdot I_D\Rightarrow I_D=\dfrac{5-V_{GS}}{10\text{k}}$ … (2)''',
         r'''Equate (1) and (2): $0.5(V_{GS}-0.8)^2=5-V_{GS}\Rightarrow V_{GS}^2+0.4V_{GS}-9.36=0$''',
         r'''$V_{GS}=2.87$ V or $-3.27$ V. Reject the negative root (below $V_t$).''',
         r'''$I_D=(5-2.87)/10\text{k}=0.213$ mA'''],
  a=r'''$V_{GS}=V_{DS}=2.87$ V, $I_D=0.213$ mA''',
  watch=[r'''Always keep the root with $V_{GS}>V_t$.''', r'''Diode-connected (G = D) is the input transistor of every current mirror.'''])

q(k='b2', t='Current-source bias', part='a', src='class', ref='Rec 18 · 19:40', tags=['Biasing'], img=['b_cs'],
  q=r'''Gate grounded, $R_D=2$ kΩ to $+5$ V, source fed by a 2 mA current source to $-5$ V. $V_t=1$ V, $k_n'(W/L)=4$ mA/V². Find $V_D$, $V_{GS}$, $V_S$.''',
  steps=[r'''The current source fixes $I_D=2$ mA.''',
         r'''Drain: $V_D=5-I_DR_D=5-2\text{m}\times2\text{k}=1$ V''',
         r'''Saturation: $V_{GS}=\sqrt{\dfrac{2I_D}{k_n'(W/L)}}+V_t=\sqrt{\dfrac{2\times2}{4}}+1=2$ V''',
         r'''$V_{GS}=V_G-V_S=0-V_S\Rightarrow V_S=-2$ V''',
         r'''Check: $V_{DS}=1-(-2)=3$ V $>V_{OV}=1$ V ✓ saturation'''],
  a=r'''$V_D=1$ V, $V_{GS}=2$ V, $V_S=-2$ V''')

q(k='b3', t='Current mirror', part='a', src='class', ref='Rec 18 · 25:00', tags=['Biasing'], img=['b_mir','b_multi'],
  q=r'''Show how the output current $I_2$ of a two-transistor NMOS current mirror depends on the reference current $I_1$. Then extend it to $n$ outputs.''',
  steps=[r'''$Q_1$ is diode-connected, so it is in saturation and sets $V_{GS}$ for the reference current $I_1$.''',
         r'''Both gates and both sources are joined, so $Q_2$ has the same $V_{GS}$.''',
         r'''$\dfrac{I_1}{I_2}=\dfrac{\tfrac12k_n'(W/L)_1(V_{GS}-V_t)^2}{\tfrac12k_n'(W/L)_2(V_{GS}-V_t)^2}=\dfrac{(W/L)_1}{(W/L)_2}$''',
         r'''$I_2=I_1\dfrac{(W/L)_2}{(W/L)_1}$ (needs $Q_2$ to stay in saturation).''',
         r'''Multiple outputs: every transistor sharing that gate line copies the current, $I_n=I_r\dfrac{(W/L)_n}{(W/L)_r}$.'''],
  a=r'''$I_2=I_1\,\dfrac{(W/L)_2}{(W/L)_1}$''')

# ---------------- PART A · SMALL SIGNAL ----------------
q(k='a1', t='Why biasing? 5 mV straight into the gate', part='a', src='class', ref='Rec 19 · 12:50', tags=['Small-signal'], img=['a_5mv','ssq'],
  q=r'''An NMOS amplifier with $V_{DD}=5$ V, $R_D=1$ kΩ, $V_t=0.8$ V, $k_n'(W/L)=1$ mA/V². A 5 mV $\sin\omega t$ signal is applied <b>directly</b> to the gate, with no DC. What happens, and how does biasing fix it?''',
  steps=[r'''With only the signal at the gate, $v_{GS}$ never goes above 5 mV, far below $V_t=0.8$ V. The transistor stays in <b>cutoff</b>.''',
         r'''No drain current flows, so $v_O=V_{DD}=5$ V the whole time. Nothing is amplified.''',
         r'''Biasing: add a DC voltage in series with the signal (the professor's "helping hand"), e.g. $V_{GS}=1$ V. The gate now swings between 0.995 V and 1.005 V.''',
         r'''That is always above $V_t=0.8$ V, so the transistor stays on (saturation) through the whole cycle: the Q-point sits on the steep part of the VTC and the signal can be amplified.''',
         r'''<i>Going further (not done in class):</i> $V_{OV}=0.2$ V, $I_D=0.02$ mA, $g_m=0.2$ mA/V, $A_v=-g_mR_D=-0.2$, so $v_o\approx-1\sin\omega t$ mV. Q is very close to cutoff, which is why this gain is tiny.'''],
  a=r'''Unbiased, the 5 mV signal cannot switch the MOSFET on ($V_t=0.8$ V), so $v_O$ stays at 5 V. Biasing adds DC so the gate stays above $V_t$ and the transistor can amplify.''',
  watch=[r'''From the lecture: if asked why we bias an amplifier, say it is to overcome the threshold voltage needed to switch the transistor on, by adding DC to the AC input.'''])
q(k='a2', t='Deriving gm (small-signal)', part='a', src='class', ref='Rec 19 · 35:00', tags=['Small-signal'], img=['pi'],
  q=r'''Write $v_{GS}=V_{GS}+v_{gs}$ and show that the drain current splits into a DC part and a small-signal part $i_d=g_mv_{gs}$. Give three forms of $g_m$.''',
  steps=[r'''$i_D=\tfrac12k_n'\tfrac WL(V_{GS}+v_{gs}-V_t)^2$''',
         r'''$=\tfrac12k_n'\tfrac WL\left[(V_{GS}-V_t)^2+2v_{gs}(V_{GS}-V_t)+v_{gs}^2\right]$''',
         r'''Small signal: drop $v_{gs}^2$ (needs $v_{gs}\ll2V_{OV}$).''',
         r'''$i_D\approx\underbrace{\tfrac12k_n'\tfrac WL V_{OV}^2}_{I_D\ (\text{DC})}+\underbrace{k_n'\tfrac WL V_{OV}\,v_{gs}}_{i_d\ (\text{ac})}$''',
         r'''$g_m=\dfrac{\partial i_D}{\partial v_{GS}}\Big|_Q=k_n'\tfrac WL V_{OV}=\sqrt{2k_n'\tfrac WL I_D}=\dfrac{2I_D}{V_{OV}}$'''],
  a=r'''$g_m=k_n'\frac WL V_{OV}=\sqrt{2k_n'\frac WL I_D}=\dfrac{2I_D}{V_{OV}}$''')

q(k='p1', t='Exam 1 · Q1 · gm, ro, VA table', part='a', src='prev', ref='Previous final 1 · Q1 (10%)', tags=['Small-signal'], img=[],
  q=r'''For a suitably biased NMOS with $k_n'(W/L)=1$ mA/V² and $V_{tn}=1$ V, complete the table.
<table class="mini qtab"><tr><th></th><th>Column 1</th><th>Column 2</th></tr><tr><td>$V_{GS}$ (V)</td><td>2.5</td><td>?</td></tr><tr><td>$\lambda$ (V⁻¹)</td><td>0.100</td><td>?</td></tr><tr><td>$V_A$ (V)</td><td>?</td><td>100</td></tr><tr><td>$I_D$ (mA)</td><td>?</td><td>0.1</td></tr><tr><td>$r_o$ (Ω)</td><td>?</td><td>?</td></tr><tr><td>$g_m$ (mA/V)</td><td>?</td><td>?</td></tr></table>''',
  steps=[r'''<b>Column 1.</b> $V_{OV}=2.5-1=1.5$ V, $g_m=k_n'\tfrac WL V_{OV}=1.5$ mA/V''',
         r'''$I_D=\tfrac12(1\text{m})(1.5)^2=1.125$ mA''',
         r'''$r_o=\dfrac{1}{\lambda I_D}=\dfrac{1}{0.1\times1.125\text{m}}=8.89$ kΩ; $V_A=1/\lambda=10$ V''',
         r'''<b>Column 2.</b> $\lambda=1/V_A=0.01$ V⁻¹, $r_o=V_A/I_D=100/0.1\text{m}=1$ MΩ''',
         r'''$g_m=\sqrt{2(1\text{m})(0.1\text{m})}=0.447$ mA/V''',
         r'''$V_{OV}=2I_D/g_m=0.2/0.447=0.447$ V, so $V_{GS}=1.447$ V'''],
  a=r'''Col 1: $V_A=10$ V, $I_D=1.125$ mA, $r_o=8.89$ kΩ, $g_m=1.5$ mA/V · Col 2: $V_{GS}=1.45$ V, $\lambda=0.01$, $r_o=1$ MΩ, $g_m=0.447$ mA/V''',
  watch=[r'''$r_o$ is in Ω in the table: 8889 Ω and $10^6$ Ω.''', r'''Your notes match this answer ✓''', r'''The same table is Q1 of the second past final. That worked solution gives $V_{GS}=0.55$ V for column 2, which is wrong: $(V_{GS}-1)^2=0.2$ gives $V_{GS}=1+0.447=1.447$ V.'''])

q(k='h39', t='HW 6.39 · gm and ro', part='a', src='hw', ref='HW5', tags=['Small-signal'], img=[],
  q=r'''$\mu_nC_{ox}=0.4$ mA/V², $W/L=20$, $V_t=0.5$ V, $V_A=5$ V. Find $g_m$ and $r_o$ when (a) $V_{GS}=0.75$ V, (b) $I_D=0.5$ mA.''',
  steps=[r'''$k_n=0.4\times20=8$ mA/V²''',
         r'''(a) $V_{OV}=0.25$ V, $g_m=8\times0.25=2$ mA/V, $I_D=\tfrac12(8)(0.25)^2=0.25$ mA, $r_o=5/0.25=20$ kΩ''',
         r'''(b) $0.5=\tfrac12(8)V_{OV}^2\Rightarrow V_{OV}=0.354$ V''',
         r'''$g_m=2I_D/V_{OV}=2.83$ mA/V, $r_o=5/0.5=10$ kΩ'''],
  a=r'''(a) 2 mA/V, 20 kΩ · (b) 2.83 mA/V, 10 kΩ''',
  watch=[r'''Doubling $I_D$ raises $g_m$ only by $\sqrt2$ but halves $r_o$.'''])

# ---------------- PART A · CS AMPLIFIER ----------------
q(k='a3', t='Roles of the CS components', part='a', src='class', ref='Rec 21 · 9:10', tags=['CS amplifier'], img=['cs'],
  q=r'''In the common-source amplifier, what does each of $R_{G1},R_{G2},R_S,R_D,C_{C1},C_{C2},C_S$ do?''',
  steps=[r'''$R_{G1},R_{G2}$: switch the MOSFET on and set the DC bias (Q-point).''',
         r'''$R_S$: makes the Q-point stable (negative feedback on $I_D$).''',
         r'''$R_D$: converts the drain current into an output voltage.''',
         r'''$C_{C1}$: blocks DC from the input source.''',
         r'''$C_{C2}$: stops DC from reaching the load.''',
         r'''$C_S$: shorts $R_S$ for ac, which gives a higher voltage gain.'''],
  a=r'''Bias · stability · I→V · block DC in · block DC out · higher gain''')

q(k='a8', t='What makes CS, CG and CD "common"?', part='a', src='class', ref='Slide 22 · stressed in class ("learn/understand")', tags=['CG / CD','CS amplifier'], img=['cfg'],
  q=r'''Explain what the word "common" means in common source, common gate and common drain. For each, say where the input goes in, where the output comes out, and which terminal is common.''',
  steps=[r'''"Common" is the terminal shared by the input and the output: it sits at ac ground, so both signals are measured from it.''',
         r'''<b>Common source (CS):</b> input at the gate, output at the drain, source common (grounded or bypassed). Inverting, high gain.''',
         r'''<b>Common gate (CG):</b> input at the source, output at the drain, gate common (grounded or bypassed with $C_G$). Non-inverting, low $R_{in}=1/g_m$.''',
         r'''<b>Common drain (CD, source follower):</b> input at the gate, output at the source, drain common ($V_{DD}$ is ac ground). Gain just under 1, low $R_o$: a buffer.'''],
  a=r'''CS: source common · CG: gate common · CD: drain common (the terminal that is in both the input and output loops, at ac ground)''')

q(k='a4', t='CS amplifier: derive Rin, Av, Ro, Ai', part='a', src='class', ref='Rec 20 · 22:00 and Rec 21 · 18:40', tags=['CS amplifier'], img=['a_csd','csac'],
  q=r'''Common-source amplifier with divider bias $R_1,R_2$ (= $R_{G1},R_{G2}$), coupling capacitors, load $R_L$, source $v_{sig}$ with $R_{sig}$. Draw the ac equivalent and derive $R_{in}$, $A_v$, $R_o$, $A_i$.''',
  steps=[r'''ac circuit: kill DC sources ($V_{DD}\to$ ground), short the capacitors, replace the MOSFET with the π-model.''',
         r'''$R_{in}=\dfrac{v_x}{i_x}=R_1\parallel R_2=R_G$ (no gate current)''',
         r'''$v_o=-g_mv_{gs}(r_o\parallel R_D\parallel R_L)$ so $\dfrac{v_o}{v_{gs}}=-g_m(r_o\parallel R_D\parallel R_L)$''',
         r'''Input divider: $\dfrac{v_{gs}}{v_{sig}}=\dfrac{R_{in}}{R_{in}+R_{sig}}$''',
         r'''$A_v=\dfrac{v_o}{v_{sig}}=-g_m(r_o\parallel R_D\parallel R_L)\dfrac{R_{in}}{R_{in}+R_{sig}}$''',
         r'''$R_o$: set $v_{sig}=0$ so $v_{gs}=0$ and the source is open: $R_o=r_o\parallel R_D$''',
         r'''$A_i=\dfrac{i_L}{i_{sig}}=\dfrac{v_o/R_L}{v_{sig}/(R_{sig}+R_{in})}=A_v\dfrac{R_{sig}+R_{in}}{R_L}=-g_m(r_o\parallel R_D\parallel R_L)\dfrac{R_{in}}{R_L}$'''],
  a=r'''$R_{in}=R_1\parallel R_2$ · $A_v=-g_m(r_o\|R_D\|R_L)\frac{R_{in}}{R_{in}+R_{sig}}$ · $R_o=r_o\|R_D$ · $A_i=-g_m(r_o\|R_D\|R_L)\frac{R_{in}}{R_L}$''',
  watch=[r'''$R_o$ does <b>not</b> include $R_L$: it is what the load sees.''', r'''Minus sign = output is an inverted copy of the input.'''])

q(k='a5', t='CS with a bypassed source resistor', part='a', src='class', ref='Rec 20 · 56:50', tags=['CS amplifier'], img=['a_byp'],
  q=r'''Same amplifier but with $R_S$ in the source, bypassed by $C_3$. What changes in the ac analysis?''',
  steps=[r'''For ac, $C_3$ is a short, so the source is at ac ground and $R_S$ disappears.''',
         r'''The ac equivalent is identical to the previous one: $R_G=R_1\parallel R_2$ at the gate, $g_mv_{gs}\parallel r_o\parallel R_D\parallel R_L$ at the drain.''',
         r'''$R_S$ only matters in the DC (Q-point) calculation.'''],
  a=r'''Nothing changes in ac: same $R_{in}$, $A_v$, $R_o$, $A_i$. $R_S$ only enters the DC bias.''')

q(k='a6', t='CS numeric example', part='a', src='class', ref='Rec 21 · 31:00', tags=['CS amplifier'], img=['cs'],
  q=r'''$V_t=1$ V, $k_n=1$ mA/V², $V_{DD}=15$ V, $\lambda=0$, $R_{sig}=1$ kΩ, $R_{G1}=8$ MΩ, $R_{G2}=7$ MΩ, $R_D=R_S=10$ kΩ, $R_L=1$ MΩ. Calculate $R_{in}$, $A_v$, $R_o$, $A_i$.''',
  steps=[r'''Q-point first. $V_G=15\cdot\dfrac{7}{15}=7$ V, so $V_{GS}=7-10\text{k}\cdot I_D$''',
         r'''$I_D=0.5\text{m}(V_{GS}-1)^2$ and $I_D=\dfrac{7-V_{GS}}{10\text{k}}$''',
         r'''Solve: $V_{GS}=2$ V (or $-0.2$ V, rejected), $I_D=0.5$ mA''',
         r'''$r_o=\dfrac1{\lambda I_D}=\infty$; $g_m=1\text{m}(2-1)=1$ mA/V''',
         r'''$R_{in}=8\text{M}\parallel7\text{M}=3.73$ MΩ''',
         r'''$A_v=-1\text{m}(\infty\parallel10\text{k}\parallel1\text{M})\times\dfrac{3.73\text{M}}{3.73\text{M}+1\text{k}}\approx-10$''',
         r'''$R_o=\infty\parallel10\text{k}=10$ kΩ''',
         r'''$A_i=-1\text{m}\times(10\text{k}\parallel1\text{M})\times\dfrac{3.73\text{M}}{1\text{M}}=-37.3$'''],
  a=r'''$R_{in}=3.73$ MΩ, $A_v\approx-10$ V/V, $R_o=10$ kΩ, $A_i=-37.3$ A/A''',
  watch=[r'''Find the Q-point before anything else: $g_m$ depends on it.''', r'''$10\text{k}\parallel1\text{M}=9.9$ kΩ, which the board rounds to 10 kΩ.'''])

q(k='a7', t='Design a CS amplifier for Av = −10', part='a', src='class', ref='Rec 21 · 58:50 to Rec 22 · 31:20', tags=['Design'], img=['cs'],
  q=r'''Design a CS amplifier: $A_v=-10$, $V_{DD}=15$ V, $V_{tn}=1$ V, $k_n'(W/L)=1$ mA/V², $\lambda=0$, $R_L\gg R_D$, $R_{sig}\ll R_{in}$. Find $R_D,R_S,R_{G1},R_{G2}$.''',
  steps=[r'''With $r_o=\infty$, $R_L\gg R_D$, $R_{in}\gg R_{sig}$: $A_v\approx-g_mR_D$, so $g_m=\dfrac{10}{R_D}$ … (1)''',
         r'''Assume the supply splits equally: $V_{RD}=V_{DS}=V_{RS}=5$ V (Q in the middle of the load line).''',
         r'''$I_D=5/R_D$, so $g_m=\sqrt{2k_n I_D}=\sqrt{2\times1\text{m}\times5/R_D}$ … (2)''',
         r'''Equate: $\dfrac{100}{R_D^2}=\dfrac{10\times10^{-3}}{R_D}\Rightarrow R_D=10$ kΩ, $I_D=0.5$ mA''',
         r'''$R_S=5/0.5\text{m}=10$ kΩ''',
         r'''$V_{GS}=\sqrt{2I_D/k_n}+V_t=\sqrt{1}+1=2$ V, so $V_G=V_{GS}+V_S=7$ V''',
         r'''$7=15\dfrac{R_{G2}}{R_{G1}+R_{G2}}$. Pick $R_{G1}+R_{G2}=15$ MΩ (large, so $R_{in}\gg R_{sig}$): $R_{G2}=7$ MΩ, $R_{G1}=8$ MΩ'''],
  a=r'''$R_D=R_S=10$ kΩ, $R_{G1}=8$ MΩ, $R_{G2}=7$ MΩ ($I_D=0.5$ mA, $V_{GS}=2$ V)''',
  watch=[r'''This design gives exactly the circuit of the numeric example: check it by analysing it.''',
         r'''From Rec 22: the 5/5/5 split is only a starting point. Any $V_{DS}$ that keeps the transistor in saturation is fine; check the gain afterwards. $R_{G1}+R_{G2}$ can be any MΩ value (it sets $R_{in}\gg R_{sig}$); GΩ resistors are hard to buy.''',
         r'''If $\lambda$ is not given, take $\lambda=0$ (Rec 22).'''])

q(k='p4', t='Exam 1 · Q4 · CS analysis and design', part='a', src='prev', ref='Previous final 1 · Q4 (40%)', tags=['CS amplifier','Design'], img=['cs','csac'],
  q=r'''For the common-source amplifier: (A) draw the ac equivalent circuit; (B) derive $R_{in}$, $A_v$, $R_o$, $A_i$; (C) design it for $V_{DD}=20$ V, $A_v=-15$, $R_L=2$ MΩ, $R_{sig}=0.1$ kΩ, $V_{DSQ}=10$ V, $V_{tn}=0.8$ V, $k_n'(W/L)=1$ mA/V², $\lambda=0$; (D) calculate $R_{in}$, $R_o$, $A_i$.''',
  steps=[r'''(A) Short capacitors, ground $V_{DD}$: $R_{sig}$ → gate with $R_{G1}\parallel R_{G2}$ to ground; drain: $g_mv_{gs}\parallel r_o\parallel R_D\parallel R_L$; source at ac ground ($C_S$).''',
         r'''(B) $R_{in}=R_{G1}\|R_{G2}$, $A_v=-g_m(r_o\|R_D\|R_L)\frac{R_{in}}{R_{in}+R_{sig}}$, $R_o=r_o\|R_D$, $A_i=A_v\frac{R_{sig}+R_{in}}{R_L}$''',
         r'''(C) $V_{DS}=10$ V leaves 10 V: put 5 V across $R_D$ and 5 V across $R_S$ ($V_D=15$ V, $V_S=5$ V). $I_D=5/R_D$''',
         r'''$A_v\approx-g_mR_D$: $15=\sqrt{2(1\text{m})\frac{5}{R_D}}\,R_D\Rightarrow225=0.01R_D\Rightarrow R_D=22.5$ kΩ''',
         r'''$I_D=5/22.5\text{k}=0.222$ mA, $R_S=5/0.222\text{m}=22.5$ kΩ''',
         r'''$V_{GS}=\sqrt{2(0.222)/1}+0.8=1.467$ V, $V_G=1.467+5=6.47$ V''',
         r'''Pick $R_{G1}+R_{G2}=20$ MΩ: $R_{G2}=6.47$ MΩ, $R_{G1}=13.53$ MΩ''',
         r'''(D) $R_{in}=6.47\text{M}\parallel13.53\text{M}=4.37$ MΩ, $R_o=R_D=22.5$ kΩ''',
         r'''$A_i=-15\times\dfrac{0.1\text{k}+4.37\text{M}}{2\text{M}}=-32.8$ A/A'''],
  a=r'''$R_D=R_S=22.5$ kΩ, $R_{G1}=13.5$ MΩ, $R_{G2}=6.47$ MΩ · $R_{in}=4.37$ MΩ, $R_o=22.5$ kΩ, $A_i\approx-32.8$''',
  watch=[r'''Your notes skip $R_S$. It is part of the design: $R_S=22.5$ kΩ.''',
         r'''Using the exact $g_m(R_D\|R_L)=14.8$ instead of 15 gives $A_i=-32.4$. Either is fine if you state the approximation.''',
         r'''The 5 V / 5 V split is your choice; say it out loud in the answer (class did the same with 5/5/5).'''])

q(k='h27', t='HW 6.27 · Discrete CS amplifier', part='a', src='hw', ref='HW5', tags=['CS amplifier'], img=['cs'],
  q=r'''$V_t=1$ V, $k_n=4$ mA/V², $V_A=100$ V, $V_{DD}=15$ V, $R_{G1}=10$ MΩ, $R_{G2}=5$ MΩ, $R_D=16$ kΩ, $R_S=7$ kΩ, $R_L=16$ kΩ, $R_{sig}=200$ kΩ. Verify $I_D=0.5$ mA, $V_D=7$ V, then find $g_m$, $r_o$, $R_{in}$ and the overall gain.''',
  steps=[r'''$V_G=15\times5/15=5$ V. Try $V_{GS}=1.5$ V: $I_D=\tfrac12(4)(0.5)^2=0.5$ mA''',
         r'''$V_S=0.5\times7=3.5$ V and $V_{GS}+V_S=5$ V ✓; $V_D=15-0.5\times16=7$ V; $7>V_G-V_t=4$ ✓ sat''',
         r'''$g_m=2I_D/V_{OV}=2$ mA/V, $r_o=V_A/I_D=200$ kΩ''',
         r'''$R_{in}=10\text{M}\parallel5\text{M}=3.33$ MΩ, $\dfrac{v_{gs}}{v_{sig}}=\dfrac{3.33}{3.53}=0.94$''',
         r'''$\dfrac{v_o}{v_{gs}}=-2\times(200\|16\|16)=-2\times7.69=-15.4$''',
         r'''$\dfrac{v_o}{v_{sig}}=0.94\times(-15.4)=-14.5$ V/V'''],
  a=r'''$g_m=2$ mA/V, $r_o=200$ kΩ, $R_{in}=3.33$ MΩ, $G_v=-14.5$ V/V''')

q(k='h91', t='HW 6.91 · Four-resistor bias design', part='a', src='hw', ref='HW5', tags=['Design','Biasing'], img=[],
  q=r'''$V_{DD}=9$ V, $V_t=0.7$ V, $k_n=5$ mA/V², $\lambda=0$, $I_D=0.2$ mA, about $V_{DD}/3$ across $R_S$ and $R_D$, larger gate resistor 22 MΩ. Design the bias.''',
  steps=[r'''$0.2=\tfrac12(5)V_{OV}^2\Rightarrow V_{OV}=0.28$ V, $V_{GS}\approx1$ V''',
         r'''$V_S=3$ V: $R_S=3/0.2=15$ kΩ; $I_DR_D=3$ V: $R_D=15$ kΩ''',
         r'''$V_G=3+1=4$ V. $R_{G1}$ drops 5 V and $R_{G2}$ drops 4 V, so $R_{G1}=22$ MΩ''',
         r'''$R_{G2}=22\times4/5=17.6\to18$ MΩ''',
         r'''Margin: $V_D\approx6$ V vs. edge $V_G-V_t=3.3$ V: 2.7 V of headroom'''],
  a=r'''$R_{G1}=22$ MΩ, $R_{G2}=18$ MΩ, $R_S=R_D=15$ kΩ''')

# ---------------- PART A · OTHER CONFIGURATIONS ----------------
q(k='s1', t='CS with an unbypassed source resistor', part='a', src='slides', ref='Slide 26 · Fig 6.37 (not worked in class)', tags=['CS amplifier'], img=['csrs'],
  q=r'''CS amplifier with $R_s$ left in the source (no bypass capacitor). Using the T-model, find $R_{in}$, $A_v=v_o/v_i$ and $R_o$.''',
  steps=[r'''T-model: the gate sees $1/g_m$ to the source and draws no current, so $R_{in}=\infty$ (with bias: $R_{G1}\|R_{G2}$).''',
         r'''$v_i$ drives $1/g_m$ in series with $R_s$: $i=\dfrac{v_i}{1/g_m+R_s}$''',
         r'''The same $i$ flows out of the drain: $v_o=-iR_D$''',
         r'''$A_v=-\dfrac{R_D}{1/g_m+R_s}=-\dfrac{g_mR_D}{1+g_mR_s}$ (with a load: replace $R_D$ by $R_D\|R_L$)''',
         r'''$R_o=R_D$'''],
  a=r'''$R_{in}=\infty$, $A_v=-\dfrac{g_mR_D}{1+g_mR_s}$, $R_o=R_D$''',
  watch=[r'''$R_s$ cuts the gain by $(1+g_mR_s)$. That is why $C_S$ "enables a higher gain".'''])

q(k='h25', t='HW 6.25 · T-model with RS', part='a', src='hw', ref='HW5', tags=['CS amplifier'], img=['csrs'],
  q=r'''NMOS amplifier with $R_D$ at the drain and $R_S$ at the source, input $v_i$ at the gate. Find $v_s/v_i$ and $v_d/v_i$ using the T-model.''',
  steps=[r'''$i=\dfrac{v_i}{1/g_m+R_S}$''',
         r'''$v_s=iR_S\Rightarrow\dfrac{v_s}{v_i}=\dfrac{g_mR_S}{1+g_mR_S}$''',
         r'''$v_d=-iR_D\Rightarrow\dfrac{v_d}{v_i}=-\dfrac{g_mR_D}{1+g_mR_S}$''',
         r'''Check: $R_S=0$ gives $-g_mR_D$ ✓'''],
  a=r'''$\dfrac{v_s}{v_i}=\dfrac{g_mR_S}{1+g_mR_S}$, $\dfrac{v_d}{v_i}=-\dfrac{g_mR_D}{1+g_mR_S}$''')

q(k='s2', t='Common-gate amplifier: Rin, Av, Ro, Ai', part='a', src='class', ref='Rec 21 · 54:40 (take-home) · slide 28', tags=['CG / CD'], img=['a_cgb','cg'],
  q=r'''Class circuit: gate biased by $R_{G1},R_{G2}$ and bypassed to ground by $C_G$; signal $v_{sig}$ with $R_{sig}$ coupled by $C_1$ into the source; $R_S$ from source to ground; $R_D$ to $V_{DD}$; load $R_L$ through $C_2$. Take $\lambda=0$. Derive $R_{in}$, $A_v=v_o/v_{sig}$, $R_o$ and $A_i$.''',
  steps=[r'''ac circuit: $V_{DD}\to$ ground, short $C_G$, $C_1$, $C_2$. The gate is at ac ground. Use the T-model: $1/g_m$ between the source and the grounded gate.''',
         r'''$R_{in}$ (seen by the source after $R_{sig}$): $R_S$ in parallel with $1/g_m$, so $R_{in}=R_S\parallel\dfrac1{g_m}$''',
         r'''Input divider: $v_i=v_{sig}\dfrac{R_{in}}{R_{in}+R_{sig}}$''',
         r'''Gate grounded, so $v_{gs}=-v_i$. The drain current $g_mv_{gs}=-g_mv_i$ flows in $R_D\parallel R_L$: $v_o=g_mv_i(R_D\parallel R_L)$, positive, so CG is <b>non-inverting</b>.''',
         r'''$A_v=\dfrac{v_o}{v_{sig}}=g_m(R_D\parallel R_L)\dfrac{R_{in}}{R_{in}+R_{sig}}$''',
         r'''$R_o$: set $v_{sig}=0$ and look back from $R_L$: the drain is a current source ($r_o=\infty$) in parallel with $R_D$, so $R_o=R_D$''',
         r'''$A_i=\dfrac{v_o/R_L}{v_{sig}/(R_{sig}+R_{in})}=A_v\dfrac{R_{sig}+R_{in}}{R_L}=g_m(R_D\parallel R_L)\dfrac{R_{in}}{R_L}$'''],
  a=r'''$R_{in}=R_S\|\frac1{g_m}$ · $A_v=+g_m(R_D\|R_L)\frac{R_{in}}{R_{in}+R_{sig}}$ · $R_o=R_D$ · $A_i=g_m(R_D\|R_L)\frac{R_{in}}{R_L}$''',
  watch=[r'''The professor (Rec 21): the final's long amplifier problem "can be common source, common gate or common drain". CG and CD were set as take-home problems.''',
         r'''Low $R_{in}$: CG loses most of the signal if $R_{sig}$ is large.''',
         r'''Slide 28 version (no bias resistors): drop $R_S$ and $R_L$: $R_{in}=1/g_m$, $A_v=g_mR_D\frac{1/g_m}{1/g_m+R_{sig}}=\frac{R_D}{R_{sig}+1/g_m}$.'''])
q(k='h82', t='HW 6.82 · CG amplifier numbers', part='a', src='hw', ref='HW5', tags=['CG / CD'], img=['cg'],
  q=r'''CG amplifier: $g_m=5$ mA/V, $R_D=R_L=5$ kΩ, $R_{sig}=250$ Ω. Find $R_{in}$ and the overall gain. By what factor must $I_D$ change so that $R_{in}=R_{sig}$?''',
  steps=[r'''$R_{in}=1/g_m=200$ Ω''',
         r'''$G_v=\dfrac{0.2}{0.2+0.25}\times5\times(5\|5)=0.444\times12.5=5.56$ V/V''',
         r'''$R_{in}=250$ Ω needs $g_m=4$ mA/V, a factor 0.8''',
         r'''$g_m\propto\sqrt{I_D}$, so $I_D$ must change by $0.8^2=0.64$'''],
  a=r'''$R_{in}=200$ Ω, $G_v=5.56$ V/V, $I_D\times0.64$''')

q(k='s3', t='Common-drain (source follower): Rin, Av, Ro, Ai', part='a', src='class', ref='Rec 21 · 57:10 (take-home) · slides 30–31', tags=['CG / CD'], img=['a_cdb','sf'],
  q=r'''Class circuit: gate biased by $R_{G1},R_{G2}$, signal $v_{sig}$ with $R_{sig}$ coupled by $C_1$ into the gate; drain straight to $V_{DD}$; $R_S$ from source to ground; load $R_L$ through $C_2$ at the source. Take $\lambda=0$. Derive $R_{in}$, $A_v$, $R_o$ and $A_i$.''',
  steps=[r'''ac circuit: $V_{DD}\to$ ground, so the drain is at ac ground; short $C_1$, $C_2$. Use the T-model: $1/g_m$ from the gate node to the source.''',
         r'''No gate current: $R_{in}=R_{G1}\parallel R_{G2}$''',
         r'''Input divider: $v_i=v_{sig}\dfrac{R_{in}}{R_{in}+R_{sig}}$''',
         r'''$v_i$ drives $1/g_m$ in series with $R_S\parallel R_L$: $\dfrac{v_o}{v_i}=\dfrac{R_S\parallel R_L}{(R_S\parallel R_L)+1/g_m}$, just under 1 and non-inverting''',
         r'''$A_v=\dfrac{R_{in}}{R_{in}+R_{sig}}\cdot\dfrac{R_S\parallel R_L}{(R_S\parallel R_L)+1/g_m}$''',
         r'''$R_o$: set $v_{sig}=0$ (gate at ground) and look into the source: $R_o=R_S\parallel\dfrac1{g_m}$ (add $\parallel r_o$ if $\lambda\ne0$). Small: it is a buffer.''',
         r'''$A_i=A_v\dfrac{R_{sig}+R_{in}}{R_L}=\dfrac{R_S\parallel R_L}{(R_S\parallel R_L)+1/g_m}\cdot\dfrac{R_{in}}{R_L}$'''],
  a=r'''$R_{in}=R_{G1}\|R_{G2}$ · $A_v=\frac{R_{in}}{R_{in}+R_{sig}}\frac{R_S\|R_L}{(R_S\|R_L)+1/g_m}\lesssim1$ · $R_o=R_S\|\frac1{g_m}$ · $A_i=A_v\frac{R_{sig}+R_{in}}{R_L}$''',
  watch=[r'''The final's long amplifier problem can be CS, CG or CD (Rec 21). Practise all three derivations.''',
         r'''Slide 30 version (no bias, load $R_L$ only): $R_{in}=\infty$, $A_v=\frac{R_L}{R_L+1/g_m}$, $R_o=1/g_m$.'''])
q(k='x1', t='Design a common-gate amplifier for Av = +10', part='a', src='extra', ref='Extra · same method as the Rec 22 CS design', tags=['Design','CG / CD'], img=['a_cgb'],
  q=r'''Design the class common-gate circuit for $A_v=+10$ with $V_{DD}=15$ V, $V_{tn}=1$ V, $k_n'(W/L)=1$ mA/V², $\lambda=0$, $R_L\gg R_D$ and an ideal signal source ($R_{sig}\approx0$). Find $R_D$, $R_S$, $R_{G1}$, $R_{G2}$, then check $R_{in}$.''',
  steps=[r'''With $R_L\gg R_D$, $\lambda=0$ and $R_{sig}\approx0$: $A_v\approx+g_mR_D$, so $g_m=\dfrac{10}{R_D}$ … (1)''',
         r'''Same Q-point choice as class: $V_{RD}=V_{DS}=V_{RS}=5$ V, so $I_D=5/R_D$''',
         r'''$g_m=\sqrt{2k_nI_D}=\sqrt{2(1\text{m})\frac{5}{R_D}}$ … (2). Equate (1) and (2): $\frac{100}{R_D^2}=\frac{0.01}{R_D}\Rightarrow R_D=10$ kΩ, $I_D=0.5$ mA''',
         r'''$R_S=5\text{ V}/0.5\text{ mA}=10$ kΩ''',
         r'''$V_{GS}=\sqrt{2I_D/k_n}+V_t=1+1=2$ V, so $V_G=V_{GS}+V_S=7$ V''',
         r'''Pick $R_{G1}+R_{G2}=15$ MΩ: $R_{G2}=7$ MΩ, $R_{G1}=8$ MΩ. $C_G$ then holds the gate at ac ground.''',
         r'''Check: $g_m=1$ mA/V, $R_{in}=R_S\parallel\frac1{g_m}=10\text{k}\parallel1\text{k}=0.91$ kΩ. A CG stage only reaches $A_v\approx10$ if $R_{sig}\ll1$ kΩ.'''],
  a=r'''$R_D=R_S=10$ kΩ, $R_{G1}=8$ MΩ, $R_{G2}=7$ MΩ (+ $C_G$); $R_{in}\approx0.91$ kΩ, $A_v=+10$''',
  watch=[r'''Not worked in class. Added because the professor said you may be asked to design CS, CG or CD (Rec 22); it follows the same steps as the class CS design.''',
         r'''Unlike CS, here $R_{G1},R_{G2}$ do not set $R_{in}$ (the gate is grounded by $C_G$); $R_{in}$ is small.'''])

q(k='x2', t='Design a source follower (common drain)', part='a', src='extra', ref='Extra · same method as the Rec 22 CS design', tags=['Design','CG / CD'], img=['a_cdb'],
  q=r'''Design the class common-drain circuit with $V_{DD}=15$ V, $V_{tn}=1$ V, $k_n'(W/L)=1$ mA/V², $\lambda=0$, $I_D=1$ mA and the source biased at half the supply ($V_S=7.5$ V); choose $R_{G1}+R_{G2}=15$ MΩ. Then find $R_{in}$, $A_v$ and $R_o$ for $R_L=10$ kΩ (take $R_{sig}\ll R_{in}$).''',
  steps=[r'''$R_S=V_S/I_D=7.5/1\text{m}=7.5$ kΩ''',
         r'''$V_{GS}=\sqrt{2I_D/k_n}+V_t=\sqrt2+1=2.41$ V, so $V_G=7.5+2.41=9.91$ V''',
         r'''$9.91=15\frac{R_{G2}}{15\text{M}}\Rightarrow R_{G2}=9.91$ MΩ, $R_{G1}=5.09$ MΩ''',
         r'''Saturation check: $V_{DS}=15-7.5=7.5$ V $>V_{OV}=1.41$ V ✓''',
         r'''$g_m=\sqrt{2(1\text{m})(1\text{m})}=1.41$ mA/V, so $1/g_m=0.707$ kΩ''',
         r'''$R_{in}=9.91\text{M}\parallel5.09\text{M}=3.36$ MΩ; $R_S\parallel R_L=4.29$ kΩ, $A_v\approx\frac{4.29}{4.29+0.707}=0.86$''',
         r'''$R_o=R_S\parallel\frac1{g_m}=7.5\text{k}\parallel0.707\text{k}=0.65$ kΩ'''],
  a=r'''$R_S=7.5$ kΩ, $R_{G1}=5.09$ MΩ, $R_{G2}=9.91$ MΩ · $R_{in}=3.36$ MΩ, $A_v\approx0.86$, $R_o\approx0.65$ kΩ''',
  watch=[r'''Not worked in class. Added because design questions can cover CD too (Rec 22).''',
         r'''A source follower has no $R_D$: the design is just the Q-point ($R_S$) and the gate divider. Its job is a high $R_{in}$ and a low $R_o$, not gain.'''])

# ---------------- PART C · CMOS LOGIC ----------------
q(k='c1', t='NMOS gates with a resistor load', part='c', src='class', ref='Rec 22 · 48:00', tags=['Logic gates'], img=['c_res'],
  q=r'''$V_{DD}=5$ V with a resistor pull-up. Find the truth table and function for (a) $Q_A\parallel Q_B$, (b) $Q_A$ in series with $Q_B$, (c) $Q_A$ in parallel with ($Q_B$ series $Q_C$).''',
  steps=[r'''A transistor with 5 V on its gate is a closed switch, 0 V is open. Output is low (0) only when there is a path to ground.''',
         r'''(a) Parallel: any input high pulls Y low. $V_o=5,0,0,0$ for AB = 00,01,10,11 → $\overline{Y}=A+B$: <b>NOR</b>''',
         r'''(b) Series: both must be high. $Y=5,5,5,0$ → $\overline{Y}=AB$: <b>NAND</b>''',
         r'''(c) $\overline{Y}=A+BC$'''],
  a=r'''(a) NOR $Y=\overline{A+B}$ · (b) NAND $Y=\overline{AB}$ · (c) $Y=\overline{A+BC}$''',
  watch=[r'''Parallel NMOS = OR, series NMOS = AND, and the output is the complement.'''])

q(k='c2', t='CMOS NOR gate', part='c', src='class', ref='Rec 23 · 17:00', tags=['Logic gates'], img=['nor'],
  q=r'''Build a 2-input CMOS NOR and verify its truth table.''',
  steps=[r'''$\overline{Y}=A+B$: PDN has $Q_{NA}\parallel Q_{NB}$''',
         r'''$Y=\overline{A+B}=\bar A\cdot\bar B$: PUN has $Q_{PA}$ in series with $Q_{PB}$''',
         r'''AB = 00: both PMOS on, both NMOS off → Y = 1. Any input 1: an NMOS conducts, the series PMOS path breaks → Y = 0'''],
  a=r'''PUN: PMOS in series · PDN: NMOS in parallel · Y = 1,0,0,0''')

q(k='c3', t='CMOS NAND gate', part='c', src='class', ref='Rec 23 · 17:40', tags=['Logic gates'], img=['nand'],
  q=r'''Build a 2-input CMOS NAND and verify its truth table.''',
  steps=[r'''$\overline{Y}=AB$: PDN has $Q_{NA}$ in series with $Q_{NB}$''',
         r'''$Y=\overline{AB}=\bar A+\bar B$: PUN has $Q_{PA}\parallel Q_{PB}$''',
         r'''Only AB = 11 closes the series NMOS path and opens both PMOS → Y = 0'''],
  a=r'''PUN: PMOS in parallel · PDN: NMOS in series · Y = 1,1,1,0''')

q(k='p2', t='Exam 1 · Q2 · Derive the logic function', part='c', src='prev', ref='Previous final 1 · Q2 (10%) = class Rec 23 · 21:30 = slide 15', tags=['Logic gates'], img=['cx'],
  q=r'''Derive the logic function of the CMOS circuit ($Q_{PA}$ … $Q_{PD}$ on top, $Q_{NA}$ … $Q_{ND}$ below).''',
  steps=[r'''Read the PDN (it gives $\overline Y$). $Q_{NA}$ is in series with the rest; below it $Q_{NB}$ is in parallel with ($Q_{NC}$ series $Q_{ND}$).''',
         r'''$\overline Y=A\cdot(B+C\cdot D)$''',
         r'''$Y=\overline{A(B+CD)}=\bar A+\overline{B+CD}=\bar A+\bar B\cdot\overline{CD}=\bar A+\bar B(\bar C+\bar D)$''',
         r'''Check with the PUN: $Q_{PA}$ in parallel with [$Q_{PB}$ series ($Q_{PC}\|Q_{PD}$)] → $\bar A+\bar B(\bar C+\bar D)$ ✓'''],
  a=r'''$Y=\overline{A(B+CD)}=\bar A+\bar B(\bar C+\bar D)$''',
  watch=[r'''This exact circuit was done in class (Rec 23) and is on slide 15. Your notes match ✓'''])

q(k='c4', t='Design Y = NOT[A + B(C+D)]', part='c', src='class', ref='Rec 23 · 29:00 · slide 17', tags=['Logic gates'], img=['apb'],
  q=r'''Synthesise the PDN and PUN for $Y=\overline{A+B(C+D)}$.''',
  steps=[r'''PDN from $\overline Y=A+B(C+D)$: $Q_A$ in parallel with [$Q_B$ in series with ($Q_C\|Q_D$)]''',
         r'''De Morgan: $Y=\bar A\cdot\overline{B(C+D)}=\bar A\,(\bar B+\bar C\bar D)$''',
         r'''PUN from $Y$ (PMOS take the uncomplemented inputs): $Q_A$ in series with [$Q_B$ in parallel with ($Q_C$ series $Q_D$)]''',
         r'''The PUN is the dual of the PDN: every series becomes parallel and vice versa.'''],
  a=r'''$Y=\bar A(\bar B+\bar C\bar D)$ · PDN: $A\parallel[B\text{ series }(C\|D)]$ · PUN: $A$ series $[B\parallel(C\text{ series }D)]$''')

q(k='c5', t='Design Y = NOT[A(B+C)]', part='c', src='class', ref='Rec 23 · 31:20 · slide 19', tags=['Logic gates'], img=['c_abc'],
  q=r'''Draw the CMOS circuit for $\overline Y=A(B+C)$.''',
  steps=[r'''PDN: $Q_A$ in series with ($Q_B\|Q_C$)''',
         r'''$Y=\bar A+\bar B\bar C$, so the PUN: $Q_A$ in parallel with ($Q_B$ series $Q_C$)''',
         r'''Total: 6 transistors (3 NMOS, 3 PMOS)'''],
  a=r'''PDN: $A$ series $(B\|C)$ · PUN: $A\parallel(B\text{ series }C)$''')

q(k='c6', t='Read a PUN: A series (B‖C‖D)', part='c', src='class', ref='Rec 23 · 31:30 · slide 20', tags=['Logic gates'], img=['pun3'],
  q=r'''A PUN has $Q_A$ from $V_{DD}$, then $Q_B$, $Q_C$, $Q_D$ in parallel down to Y. Find $Y$ and draw the matching PDN.''',
  steps=[r'''PMOS conducts when its input is 0, so a PUN reads in complemented inputs: series = AND, parallel = OR.''',
         r'''$Y=\bar A(\bar B+\bar C+\bar D)$''',
         r'''$\overline Y=A+BCD$: PDN is $Q_A$ in parallel with ($Q_B$ series $Q_C$ series $Q_D$)'''],
  a=r'''$Y=\bar A(\bar B+\bar C+\bar D)=\overline{A+BCD}$''')

q(k='c7', t='Design Y = ĀB̄ + C̄D̄Ē', part='c', src='class', ref='Rec 23 · 38:50 · slide 21', tags=['Logic gates'], img=['c_5in'],
  q=r'''Design the CMOS gate for $Y=\bar A\bar B+\bar C\bar D\bar E$ with $V_{DD}=5$ V.''',
  steps=[r'''$Y$ is already in complemented inputs, so write the PUN directly: ($Q_A$ series $Q_B$) in parallel with ($Q_C$ series $Q_D$ series $Q_E$)''',
         r'''$\overline Y=\overline{\bar A\bar B}\cdot\overline{\bar C\bar D\bar E}=(A+B)(C+D+E)$''',
         r'''PDN: ($Q_A\|Q_B$) in series with ($Q_C\|Q_D\|Q_E$)''',
         r'''10 transistors in total'''],
  a=r'''PUN: $(A\text{ ser }B)\parallel(C\text{ ser }D\text{ ser }E)$ · PDN: $(A\|B)$ series $(C\|D\|E)$''')

q(k='c8', t='CMOS XOR', part='c', src='slides', ref='Slide 16 · Fig 14.10 (not worked in class)', tags=['Logic gates'], img=['xor'],
  q=r'''Realise $Y=A\bar B+\bar AB$ (exclusive-OR) in CMOS.''',
  steps=[r'''PUN straight from $Y$: ($\bar A$-input series $B$-input) in parallel with ($A$-input series $\bar B$-input). PMOS gates get the complement of what appears in Y: e.g. the term $\bar A B$ needs PMOS driven by $A$ and $\bar B$.''',
         r'''$\overline Y=AB+\bar A\bar B$: PDN = ($A$ series $B$) in parallel with ($\bar A$ series $\bar B$)''',
         r'''Two inverters (not shown) make $\bar A$ and $\bar B$; here the PUN and PDN are not duals of each other.'''],
  a=r'''PUN: two series pairs in parallel · PDN: $AB\parallel\bar A\bar B$ · needs $\bar A$, $\bar B$''')

q(k='p3', t='Exam 1 · Q3 · Design Y = NOT[A(B+C)+D]', part='c', src='prev', ref='Previous final 1 · Q3 (10%)', tags=['Logic gates'], img=['q3'],
  q=r'''Design the CMOS circuit to realise $Y=\overline{A(B+C)+D}$.''',
  steps=[r'''PDN from $\overline Y=A(B+C)+D$: [$Q_A$ series ($Q_B\|Q_C$)] in parallel with $Q_D$''',
         r'''$Y=\overline{A(B+C)}\cdot\bar D=(\bar A+\bar B\bar C)\,\bar D$''',
         r'''PUN: [$Q_A$ in parallel with ($Q_B$ series $Q_C$)] in series with $Q_D$''',
         r'''8 transistors: 4 NMOS, 4 PMOS'''],
  a=r'''$Y=(\bar A+\bar B\bar C)\bar D$ · PDN: $[A\text{ ser }(B\|C)]\parallel D$ · PUN: $[A\parallel(B\text{ ser }C)]$ series $D$''',
  watch=[r'''Your notes match ✓ (PUN: A ∥ (B–C) then D in series to Y).'''])

# ---------------- PART C · INVERTER ----------------
q(k='i1', t='Inverter regions and Vit (VDD = 5 V)', part='c', src='class', ref='Rec 23 · 43:20 to Rec 24 · 43:20', tags=['Inverter'], img=['inv','invvtc'],
  q=r'''CMOS inverter, $V_{DD}=5$ V, $V_{tn}=1$ V, $V_{tp}=-1$ V, matched ($k_n'(W/L)_n=k_p'(W/L)_p$). Describe each region of the VTC, find $V_{it}$, the edges of the vertical segment, $V_{IL}$, $V_{IH}$ and the noise margins.''',
  steps=[r'''① $v_I=0$: NMOS off, PMOS on (triode) → $v_O=V_{DD}=5$ V, $i=0$''',
         r'''② $v_I=V_{DD}$: NMOS on (triode), PMOS off → $v_O=0$, $i=0$''',
         r'''③ $V_{tn}\lt v_I\lt V_{it}$: NMOS saturation, PMOS triode. $\tfrac12k_n(v_I-V_{tn})^2=k_p[(V_{DD}-v_I-|V_{tp}|)(V_{DD}-v_O)-\tfrac12(V_{DD}-v_O)^2]$, solve for $v_O$''',
         r'''④ $v_I=V_{it}$: both saturated. Matched: $V_{it}=\dfrac{5-1+1\cdot1}{1+1}=2.5$ V''',
         r'''Vertical segment: NMOS leaves saturation at $v_O=V_{it}-V_{tn}=1.5$ V, PMOS at $v_O=V_{it}+|V_{tp}|=3.5$ V''',
         r'''⑤ $V_{it}\lt v_I\lt V_{DD}$: NMOS triode, PMOS saturation; solve the mirror equation for $v_O$''',
         r'''$V_{IL}=\tfrac18(3\times5+2\times1)=2.125$ V, $V_{IH}=\tfrac18(5\times5-2)=2.875$ V''',
         r'''$NM_L=V_{IL}-V_{OL}=2.125$ V, $NM_H=V_{OH}-V_{IH}=2.125$ V'''],
  a=r'''$V_{it}=2.5$ V, segment 1.5 V to 3.5 V, $V_{IL}=2.125$ V, $V_{IH}=2.875$ V, $NM_L=NM_H=2.125$ V''')

q(k='i2', t='Derive the transition voltage Vit', part='c', src='class', ref='Rec 24 · 24:10', tags=['Inverter'], img=['inv'],
  q=r'''Derive $V_{it}$ for a CMOS inverter in terms of $V_{DD}$, $V_{tn}$, $V_{tp}$ and the $k$ values. (It is <b>not</b> on the equation sheet.)''',
  steps=[r'''At $V_{it}$ both transistors are in saturation and carry the same current: $i_{DN}=i_{DP}$''',
         r'''$\tfrac12k_n(V_{it}-V_{tn})^2=\tfrac12k_p(V_{DD}-V_{it}-|V_{tp}|)^2$ (using $V_{GSn}=V_{it}$, $V_{SGp}=V_{DD}-V_{it}$)''',
         r'''Square root: $\sqrt{k_n/k_p}\,(V_{it}-V_{tn})=V_{DD}-V_{it}-|V_{tp}|$''',
         r'''Let $r=\sqrt{k_n/k_p}$: $V_{it}(1+r)=V_{DD}-|V_{tp}|+rV_{tn}$''',
         r'''$V_{it}=\dfrac{V_{DD}-|V_{tp}|+r\,V_{tn}}{1+r}$, with $k=k'(W/L)$'''],
  a=r'''$V_{it}=\dfrac{V_{DD}-|V_{tp}|+\sqrt{\frac{k_n}{k_p}}\,V_{tn}}{1+\sqrt{\frac{k_n}{k_p}}}$''',
  watch=[r'''Matched ($r=1$) and $V_{tn}=|V_{tp}|$ gives $V_{it}=V_{DD}/2$.'''])

q(k='p5', t='Exam 1 · Q5 · CMOS inverter (VDD = 3.3 V)', part='c', src='prev', ref='Previous final 1 · Q5 (30%)', tags=['Inverter'], img=['inv','p5vtc'],
  q=r'''$V_{tn}=1$ V, $V_{tp}=-1$ V, $V_{DD}=3.3$ V, $k_n'=k_p'=40$ µA/V², $(W/L)_n=(W/L)_p=2$. (A) $Y$ when $X=0$; (B) $Y$ when $X=1.2$ V; (C) $Y$ when $X=V_{DD}$; (D) derive $X_t$; (E) calculate $X_t$; (F) noise margins; (G) sketch the VTC; (H) what happens to $X_t$ if $(W/L)_n>(W/L)_p$?''',
  steps=[r'''(A) NMOS off, PMOS on: $Y=V_{DD}=3.3$ V''',
         r'''(B) $X=1.2>V_{tn}$: NMOS saturation, PMOS triode. $k_n=k_p=80$ µA/V². $\tfrac12(0.2)^2=1.1\,u-\tfrac12u^2$ with $u=V_{SD}=3.3-Y$''',
         r'''$u^2-2.2u+0.04=0\Rightarrow u=0.0184$ V (the other root, 2.18 V, is not triode since $u\lt V_{SG}-|V_{tp}|=1.1$ V)''',
         r'''$Y=3.3-0.018=3.28$ V''',
         r'''(C) NMOS on, PMOS off: $Y=0$''',
         r'''(D) Both saturated: $X_t=\dfrac{V_{DD}-|V_{tp}|+rV_{tn}}{1+r}$, $r=\sqrt{k_n/k_p}$''',
         r'''(E) $r=1$: $X_t=\dfrac{3.3-1+1}{2}=1.65$ V''',
         r'''(F) $V_{IL}=\tfrac18(9.9+2)=1.49$ V, $V_{IH}=\tfrac18(16.5-2)=1.81$ V; $NM_L=V_{IL}-0=1.49$ V, $NM_H=3.3-1.81=1.49$ V''',
         r'''(G) Flat at 3.3 V up to $X=1$ V, vertical at $X_t=1.65$ V between $Y=2.65$ V and $Y=0.65$ V, flat at 0 V after $X=2.3$ V''',
         r'''(H) $r>1$: the NMOS is stronger, so $X_t$ drops below $V_{DD}/2$ (the VTC shifts left). E.g. $r=\sqrt2$: $X_t=1.54$ V'''],
  a=r'''A 3.3 V · B 3.28 V · C 0 V · E $X_t=1.65$ V · F $NM_L=NM_H=1.49$ V · H $X_t$ decreases''',
  watch=[r'''Your notes stop at $V_{IL}$, $V_{IH}$ (rounded to 1.5 and 1.8). The question asks for the noise <b>margins</b>: finish with $NM_L$ and $NM_H$.''',
         r'''Part H is not answered in your notes.''',
         r'''Use the equation sheet's triode form $k[V_{OV}v_{DS}-\tfrac12v_{DS}^2]$. Both of your attempts get 3.28 V ✓''',
         r'''$k=k'(W/L)=80$ µA/V², but it cancels here because the two transistors are matched.'''])

q(k='i3', t='Power: CMOS vs NMOS-resistor inverter', part='c', src='hw', ref='ADS Assignment 4', tags=['Power'], img=['pwr'],
  q=r'''$V_{DD}=5$ V, $C_L=1$ pF, input switching at $f=10$ MHz. (a) Find the dynamic power of the CMOS inverter. (b) A resistor-load NMOS inverter ($R_D=10$ kΩ) draws 0.45 mA when its output is low. Why does it burn more power?''',
  steps=[r'''$P=C_LfV_{DD}^2=(1\text{p})(10\text{M})(5)^2=0.25$ mW''',
         r'''CMOS: one transistor is always off at steady state, so no DC path from $V_{DD}$ to ground. Power is drawn only to charge $C_L$ (plus a little short-circuit current during edges).''',
         r'''NMOS-resistor: with the output low a DC current flows through $R_D$: $P_{static}=5\times0.45\text{m}=2.26$ mW, whether or not it switches.''',
         r'''Simulation: 1.25 mW average for NMOS vs 0.31 mW for CMOS, about 4× less.'''],
  a=r'''$P_{dyn}=0.25$ mW · CMOS has no static current; the resistor inverter wastes 2.26 mW whenever its output is low''',
  watch=[r'''$C_L=C_{GD1}+C_{GD2}+C_{DB1}+C_{DB2}+C_{G3}+C_{G4}+C_W$: the next gate's inputs and the wire add to the load.'''])

# ---------------- PREVIOUS FINAL #2 (rebuilt from a worked solution; question sheet not available) ----------------
q(k='e2', t='Exam 2 · Q2 · Source follower: Rin and Ro', part='a', src='prev', ref='Previous final 2 · Q2 (short)', tags=['CG / CD','Small-signal'], img=['sfq'],
  q=r'''Small-signal circuit of a source follower: $v_{sig}$ drives the gate; $g_mv_{gs}$ and $r_o$ sit between the drain (ac ground) and the source; $R_s$ goes from the source to ground; the output $v_o$ is taken at the source. Find (A) $R_{in}$ and (B) $R_o$.<br><small class="mut">Rebuilt from a worked solution; the question sheet was not included.</small>''',
  steps=[r'''(A) The gate is an open circuit: no current flows into it, so $R_{in}=\infty$''',
         r'''(B) For $R_o$: set $v_{sig}=0$ (gate grounded) and apply a test voltage $v_x$ at the source''',
         r'''$v_{gs}=0-v_x=-v_x$, so the dependent source carries $g_mv_{gs}=-g_mv_x$: a current $g_mv_x$ leaves the source node toward the drain''',
         r'''KCL at the source: $i_x=\dfrac{v_x}{R_s}+\dfrac{v_x}{r_o}+g_mv_x$''',
         r'''$R_o=\dfrac{v_x}{i_x}=R_s\parallel r_o\parallel\dfrac1{g_m}\approx\dfrac1{g_m}$ (small: a good buffer)'''],
  a=r'''$R_{in}=\infty$ · $R_o=R_s\parallel r_o\parallel\dfrac1{g_m}$''',
  watch=[r'''The worked solution has $R_{in}=0$ Ω and $R_o=R_s$. Both are wrong: the gate draws no current ($R_{in}=\infty$), and the dependent source behaves like a $1/g_m$ resistor at the source, in parallel with $R_s$ and $r_o$.'''])

q(k='e5', t='Exam 2 · Q5 · CS amplifier with an unbypassed RS', part='a', src='prev', ref='Previous final 2 · Q5 (long)', tags=['CS amplifier'], img=['e5','e5ac'],
  q=r'''CS amplifier: $V_{DD}=12$ V, $R_{G1}=300$ kΩ, $R_{G2}=200$ kΩ, $R_{sig}=2$ kΩ, $R_D=3$ kΩ, $R_S=2$ kΩ (<b>not</b> bypassed), $R_L=3$ kΩ, $V_t=1$ V, $k_n'(W/L)=20$ mA/V², $\lambda=0$. (A) Draw the ac equivalent circuit. (B) Derive $R_{in}$, $A_v$, $R_o$, $A_i$. (C) Calculate them. (D) How can the gain be increased?<br><small class="mut">Values read from a worked solution; the question sheet was not included.</small>''',
  steps=[r'''(A) Short the capacitors and ground $V_{DD}$. $R_S$ stays in the source because it is not bypassed (second figure).''',
         r'''(B) $R_{in}=R_{G1}\parallel R_{G2}$''',
         r'''With $R_S$ in the source: $v_{gs}=v_g-g_mv_{gs}R_S\Rightarrow v_{gs}=\dfrac{v_g}{1+g_mR_S}$''',
         r'''$v_o=-g_mv_{gs}(R_D\parallel R_L)\Rightarrow A_v=-\dfrac{g_m(R_D\parallel R_L)}{1+g_mR_S}\cdot\dfrac{R_{in}}{R_{in}+R_{sig}}$''',
         r'''$R_o=R_D$ (with $r_o=\infty$); $A_i=A_v\dfrac{R_{sig}+R_{in}}{R_L}$''',
         r'''(C) Q-point: $V_G=12\cdot\frac{200}{500}=4.8$ V, and $V_{GS}=4.8-2\text{k}\cdot I_D$ with $I_D=10\text{m}(V_{GS}-1)^2$''',
         r'''Solve: $V_{OV}=0.412$ V, $V_{GS}=1.41$ V, $I_D=1.69$ mA; $V_D=6.92$ V, $V_S=3.39$ V, $V_{DS}=3.53$ V $>V_{OV}$ ✓''',
         r'''$g_m=k_n'(W/L)V_{OV}=8.23$ mA/V, so $1+g_mR_S=17.5$''',
         r'''$R_{in}=120$ kΩ; $A_v=-\dfrac{8.23\text{m}\times1.5\text{k}}{17.5}\times\dfrac{120}{122}=-0.70$; $R_o=3$ kΩ; $A_i=-0.70\times\dfrac{122\text{k}}{3\text{k}}=-28.3$''',
         r'''(D) Bypass $R_S$ with a capacitor $C_S$: the $1+g_mR_S$ term disappears and $A_v=-g_m(R_D\parallel R_L)\frac{R_{in}}{R_{in}+R_{sig}}=-12.1$, about 17 times larger. $R_S$ still sets the DC bias.'''],
  a=r'''$R_{in}=120$ kΩ · $A_v\approx-0.70$ · $R_o=3$ kΩ · $A_i\approx-28.3$ · with $R_S$ bypassed $A_v\approx-12.1$''',
  watch=[r'''The worked solution assumes $V_D=6$ V, giving $I_D=2$ mA and $V_{GS}=0.8$ V, below $V_t$: the transistor would be off (the solution itself asks "less than $V_{tn}$?"). Find the Q-point from the circuit instead.''',
         r'''It also leaves $R_S$ out of the gain ($-13.19$) even though $R_S$ is unbypassed; that formula only applies after part D's bypass capacitor. With its $g_m=8.94$ mA/V, the correct unbypassed gain is still about $-0.70$.''',
         r'''If the paper really gave $V_D=6$ V, keep $I_D=2$ mA but get $V_{GS}$ from the device equation ($1.45$ V); the method is unchanged.'''])

q(k='e3', t='Exam 2 · Q3 · Read Y̅ = AB + C(A + B)', part='c', src='prev', ref='Previous final 2 · Q3 (10 marks, analysis)', tags=['Logic gates'], img=['e3'],
  q=r'''Derive the logic function of the CMOS circuit.<br><small class="mut">The question sheet was not included; the worked solution starts from $\overline Y=AB+C(A+B)$, and the circuit drawn is the one that gives it.</small>''',
  steps=[r'''Read the PDN: ($A$ series $B$) in parallel with [$C$ series ($A\parallel B$)]''',
         r'''$\overline Y=AB+C(A+B)$''',
         r'''Complement with De Morgan: $Y=\overline{AB}\cdot\overline{C(A+B)}=(\bar A+\bar B)(\bar C+\bar A\bar B)$''',
         r'''Multiply out: $Y=\bar A\bar B+\bar C(\bar A+\bar B)$. The PUN has the same shape as the PDN with complemented inputs.''',
         r'''Meaning: $\overline Y=1$ when at least two inputs are 1 (the majority, or carry, function), so $Y=1$ when at least two inputs are 0.'''],
  a=r'''$Y=\overline{AB+C(A+B)}=\bar A\bar B+\bar C(\bar A+\bar B)$''',
  watch=[r'''The worked solution's answer is correct ✓''',
         r'''This is the one gate where the PUN and PDN look identical: the majority function is its own dual.'''])

q(k='e4', t='Exam 2 · Q4 · Design Y = NOT(AB + CD)', part='c', src='prev', ref='Previous final 2 · Q4 (10 marks, synthesis)', tags=['Logic gates'], img=['e4'],
  q=r'''Design the CMOS circuit that realises $Y=\overline{AB+CD}$.''',
  steps=[r'''PDN from $\overline Y=AB+CD$: ($A$ series $B$) in parallel with ($C$ series $D$)''',
         r'''De Morgan: $Y=\overline{AB}\cdot\overline{CD}=(\bar A+\bar B)(\bar C+\bar D)$''',
         r'''PUN: ($A\parallel B$) in series with ($C\parallel D$)''',
         r'''8 transistors; the PUN is the dual of the PDN'''],
  a=r'''PDN: $(A\text{ ser }B)\parallel(C\text{ ser }D)$ · PUN: $(A\parallel B)$ series $(C\parallel D)$''',
  watch=[r'''Matches the worked solution ✓'''])

q(k='e6', t='Exam 2 · Q6 · CMOS inverter (VDD = 10 V)', part='c', src='prev', ref='Previous final 2 · Q6 (long)', tags=['Inverter','Power'], img=['inv','e6vtc'],
  q=r'''$V_{tn}=1$ V, $V_{tp}=-1$ V, $V_{DD}=10$ V, $k_n'=k_p'=50$ µA/V², $(W/L)_n=(W/L)_p=2$. Find $Y$ for $X=0$, 4 V, 7 V and $V_{DD}$; the current and power at $X=4$ V and $X=7$ V; derive and calculate $X_t$; $V_{IL}$ and $V_{IH}$; sketch the VTC; what happens to $X_t$ if $(W/L)_n>(W/L)_p$?<br><small class="mut">Parts A–K rebuilt from a worked solution; the question sheet was not included.</small>''',
  steps=[r'''(A) $X=0$: NMOS off, PMOS on: $Y=V_{DD}=10$ V''',
         r'''(B) $X=4$ V: NMOS saturation, PMOS triode. $k=k'(W/L)=100$ µA/V². $\tfrac12(4-1)^2=(10-4-1)z-\tfrac12z^2$, with $z=V_{SD}$''',
         r'''$z^2-10z+9=0\Rightarrow z=1$ or 9. Triode needs $z\lt V_{SG}-|V_{tp}|=5$, so $z=1$ V and $Y=9$ V''',
         r'''(C) $I_D=\tfrac12(100\mu)(3)^2=450$ µA. Power in $Q_P$: $V_{SD}I_D=0.45$ mW ($Q_N$: $9\times450\mu=4.05$ mW; from the supply: $10\times450\mu=4.5$ mW)''',
         r'''(D) $X=7$ V: NMOS triode, PMOS saturation: $100\mu[6y-\tfrac12y^2]=\tfrac12(100\mu)(10-7-1)^2\Rightarrow y^2-12y+4=0$''',
         r'''$y=0.343$ V or 11.66 V. Triode needs $y\lt V_{OVn}=6$ V, so $Y=0.343$ V''',
         r'''(E) $I_D=\tfrac12(100\mu)(2)^2=200$ µA. Power in $Q_N$: $0.343\times200\mu=68.6$ µW (from the supply: $10\times200\mu=2$ mW)''',
         r'''(F) $X=V_{DD}$: NMOS on, PMOS off: $Y=0$''',
         r'''(G, H) Both saturated: $X_t=\dfrac{V_{DD}-|V_{tp}|+rV_{tn}}{1+r}$, $r=\sqrt{k_n/k_p}=1$, so $X_t=\dfrac{10-1+1}{2}=5$ V''',
         r'''(I) $V_{IL}=\tfrac18(30+2)=4$ V, $V_{IH}=\tfrac18(50-2)=6$ V; $NM_L=NM_H=4$ V''',
         r'''(J) VTC: 10 V up to $X=1$ V, vertical at 5 V between $Y=6$ V and 4 V, 0 V from $X=9$ V''',
         r'''(K) $(W/L)_n>(W/L)_p\Rightarrow r>1\Rightarrow X_t$ decreases'''],
  a=r'''$Y$ = 10 V, 9 V, 0.343 V, 0 V · $I_D$ = 450 µA and 200 µA · $X_t=5$ V · $V_{IL}=4$ V, $V_{IH}=6$ V · $X_t$ decreases''',
  watch=[r'''Part E of the worked solution uses $(6-1)$ for $V_{OV}$; at $X=7$ V, $V_{OV}=7-1=6$ V. Correctly, $I_D=200$ µA (check with the PMOS: $\tfrac12\cdot100\mu\cdot2^2$), not 166 µA, and $P=68.6$ µW.''',
         r'''It is not clear whether "power" means one transistor or the whole inverter; the solution uses $V_{DS}I_D$ of one transistor. If unsure, give both.''',
         r'''Everything else matches the worked solution ✓'''])

# Figure highlights per solution step: 'ids' (space separated, figure 0) or 'n:ids' for figure n; '' = nothing highlighted.
FS = {
 'b1': ['tie q', 'q', 'rs tie', 'q rs', 'q', 'rs'],
 'b2': ['isrc', 'rd vd', 'q', 'gate vs', 'vd vs q'],
 'b3': ['0:q1 r', '0:q1 q2', '0:q1 q2', '0:q2 i2', '1:qr outs'],
 'a1': ['0:sig q', '0:rd out', '0:bat sig', '1:sat q', '1:vin vout'],
 'a2': ['pa', 'pa', 'pa', 'pa dep', 'pb dep'],
 'a3': ['rg', 'rs', 'rd', 'cc1', 'cc2 rl', 'cs'],
 'a4': ['1:sig rin gs dep ro rd rl out', '1:rin', '1:dep ro rd rl out', '1:sig rin', '1:sig dep out', '1:ro rd rol', '1:out rl'],
 'a5': ['cs rs', 'rg rd rl', 'rs'],
 'a6': ['rg', 'q rs', 'q rs', 'q', 'rg', 'q rd rl', 'rd', 'rl rg'],
 'a7': ['q rd', 'rd q rs', 'rd', 'rd', 'rs', 'q rg', 'rg'],
 'p4': ['1:sig rin gs dep ro rd rl out', '1:rin dep rol out', '0:rd q rs', '0:rd q', '0:rs', '0:q rg', '0:rg', '1:rin rol', '1:out rl sig'],
 'h27': ['rg q', 'rs rd', 'q', 'rg sig', 'rd rl q', 'sig out'],
 's1': ['q', 'q rs sig', 'rd out', 'rd rs', 'rd out'],
 'h25': ['q rs', 'rs', 'rd', 'rd'],
 's2': ['0:gate c1 c2', '0:rs q', '0:sig rs', '0:q rd rl out', '0:sig rd rl out', '0:rd', '0:rl sig'],
 'h82': ['sig q', 'sig rd out', 'sig', 'q'],
 's3': ['0:c1 c2 q', '0:rg', '0:sig rg', '0:q rs rl out', '0:sig rs rl out', '0:rs q', '0:rl sig'],
 'c1': ['i0 i1 i2', 'i0', 'i1', 'i2'],
 'c2': ['pdn', 'pun', 'uA uB y'],
 'c3': ['pdn', 'pun', 'dA dB y'],
 'p2': ['pdn', 'pdn', 'pun pdn', 'pun'],
 'c4': ['i0', '', 'i1', 'i0 i1'],
 'c5': ['i0', 'i1', 'i0 i1'],
 'c6': ['pun', 'pun', ''],
 'c7': ['pun', '', 'pdn', 'pun pdn'],
 'c8': ['pun', 'pdn', 'dA̅ dB̅ uA̅ uB̅'],
 'p3': ['pdn', '', 'pun', 'pun pdn'],
 'i1': ['1:c1', '1:c2', '1:c3', '1:c4', '1:seg', '1:c5', '1:c3 c5', '1:c1 c2'],
 'i2': ['qp qn', 'qp qn in', 'qn', 'qp', ''],
 'p5': ['0:qp out', '0:qn qp', '0:qp', '1:c3', '0:qn out', '1:c4', '1:seg c4', '1:c1 c2', '1:seg c1 c3 c4 c5 c2', '1:c4'],
 'i3': ['cl', 'qp qn', '', ''],
 'x1': ['rd q', 'rd rs q', 'rd', 'rs', 'q gate', 'gate', 'rs sig'],
 'x2': ['rs', 'q', 'rg', 'q rs', 'q', 'rg rs rl out', 'rs q'],
 'e2': ['sig gs', 'out', 'dep gs', 'rs ro dep', 'rs ro dep out'],
 'e5': ['1:sig rin gs dep ro rs rd rl out', '1:rin', '1:gs rs dep', '1:dep rd rl out sig', '1:rd rl', '0:rg rs q', '0:q rd rs', '0:q rs', '1:rin out rd rl', '0:rs'],
 'e3': ['pdn', 'pdn', '', 'pun', 'pun pdn'],
 'e4': ['pdn', '', 'pun', 'pun pdn'],
 'e6': ['0:qp out', '0:qn qp', '0:qp out', '0:qp qn', '0:qn qp', '0:qn out', '0:qn', '0:qn out', '1:c4 seg', '1:nm', '1:c1 c3 c4 c5 c2 seg', '1:c4'],
}
for _q in Q:
    if _q['k'] in FS:
        assert len(FS[_q['k']]) == len(_q['steps']), (_q['k'], len(FS[_q['k']]), len(_q['steps']))
        _q['fs'] = FS[_q['k']]
