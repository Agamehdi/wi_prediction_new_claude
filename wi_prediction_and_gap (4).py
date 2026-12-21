"""GitHub-friendly single-file WI Forecast app.

The wi_forecast modules are embedded below (charts rebuilt: bright palette,
Gantt, constraint-chain area, flying bricks, gap bridge).
Upload this file plus requirements.txt to the ROOT of your GitHub repository.
"""
from __future__ import annotations
import base64 as _base64
import zlib as _zlib
import sys as _sys
import types as _types

# Restore the original Python package in memory, without any folders.
_PACKAGE = _types.ModuleType("wi_forecast")
_PACKAGE.__package__ = "wi_forecast"
_PACKAGE.__path__ = []
_sys.modules["wi_forecast"] = _PACKAGE

def _load_module(_name, _encoded):
    _fullname = "wi_forecast." + _name
    _mod = _types.ModuleType(_fullname)
    _mod.__package__ = "wi_forecast"
    _mod.__file__ = "<embedded wi_forecast/" + _name + ".py>"
    _sys.modules[_fullname] = _mod
    setattr(_PACKAGE, _name, _mod)
    _source = _zlib.decompress(_base64.b85decode(_encoded)).decode("utf-8")
    exec(compile(_source, _mod.__file__, "exec"), _mod.__dict__)

_load_module('config',
    'c-o~^QE%He5PsLMI4A?=be861SUafjur6^61FIW2#_})>1TCE`E;K2SlmoTsf8UXm9Jg49Zqb8fk;m^o-raYXrs=v<P-<0+U1zuxT0yN1xCY^YJ2aV4e_=VUW67<{lVou~)4N8fU9jvd8YnpdHC*iwYNPjI<JKAEdnp`PQQ?*wkm7(A8Z<ZstG!WzY9|zeb-cI0q3sMIbSgU4HB26~x!-DiKOKmk=SiBTN$|p0-8nkJ7>IqVjRUTfcHt&Ai8d8?yp-Hp@;n$Fm!?n)lvR=p8!cBACmI%7T1<X98YbZvUJpUI3QURw=sANd%b?LlyeG!l|9=7+#lbj6ez719`9|!Kmi8^oKlz-bm$S>~+3ZC&yGYN&NmSKWo_mp9TxLJ`b0-(jE&2+eoMK&zQlKh(`0xDBV8hK09R-mRxigyLUP0Hww)g3_2;9K~N(mAVC}FaGyJ7DZMAQG-yjs73??L1F07m%$h0YPimY4TX=?CQzTFI3gAzt0x{7L}J<rQ13uHjkSWrUIk7)7aV=(B)YYC1fJS^m@W7;fEtX=?=eY-=F)`+5!gPCC&_LFLa||E|Dke-Cgm207fe+SS6~w-&zna4_cLBWNXiuqBsR4Onl5ZH%a224MinC8ALXOCLW#uQxChJaf>(#7hwvdnE8k@*<y|rnSOSdVM{$F3;eG+QE^-5mys8L+U0eVZO`ZLpt0hEht{IA3x@>*tf1HX4EHw;v?Mk;_A2MYC)ow-CjL5jZyA7+~~HGRM004WwF^TS8r~?Hi%S44XOc+u$iSgq58FK<R&a^OouUE!y-EpE}#;n`@=djjluhqIEHpGsj%i0T2}MYY17ZWVXVl1@>2lum2~(umli*9_7w>#dCN=TdU#@jyrvj|ebJ{kq6-P?$Nj$=o{*!;QzYf=>D9CFNHF$cl8I2I>?(Xo5+7y>HEtRZ)@z+IR~g;5UiRoGPe{M%R6eviz9spvK#vWe1-P!27!#W3xliXLUEN)$Q%Ki$@BHg#c@@6IPNKEx*k$e-EitS71hS2&-Km_T_<|=tHxMS@9gv`{6fOAjG((q(WV{IrAk5<xbkEQ_PNQnj4;z2wr$sg5upYS?{rK*l3?*1oA7vE0iA7mYLFzKh#e!yxIfv}$nDjWrA{>oU1>QOzTPBG5co61uNLPL%1*A%kmSYD^{swJjdKm')
_load_module('io',
    'c-oCuZExE)5dN-T!Kq)Q)KS;2z<>-I=B7^TAqj%mXg?SR!AO+NRTedpisN<t@4KT&y*NobBXuS6c*nbY?zwXqhM%SSawp{%Qc9MKYC~9+6H(QTA+_Q)Q_KiiC1Dr_g_1i$Y0;QQaY~8U)lwNaP)TE@bkNG=%&@FvT667%x}_j+D>WEmn!sP3yK_k<t3qu2nG30S#<V%Nt3j~%IGZgOBqdRJF+HDO&X@DqBAk$Le*GuCoi6*A*{9j{(!O0yZ*Jz-AE-SW#z7GL(O<=WlQ}x8&jJD;aP!7`&0P@mgz&!`anDL#8Db>a$(-f|c|{7AwGX>`gAbx2X3NR_ugM#tGbL(cgJ#w8dpNDnz|-VCSiewg$BF&CAa_i2qU2tam#v(AnGjjoWm0oR_Pi`l?WR=+rbQ`?;Ez<kz(B*@oy37;tcFJvwI_G1t|7@!+~kEdLQa1t=Qj)R>WWpOkYx^!mol^Ig~wa2xw@A^S#6pd1KN&n@h`c?%ct#ss2Y4YRsJZ+c~%P8G3>77kdd4hL~)kWy~AQuGqa^q(YvN7xQg*sxyZ~)8#Ni(TDNI?D8U-6&mJ;fUWk$(YiOMpS|h?!veKlGifBxlLzO7t6@ZLO4`rgaoEut!3B9(5Vc(r^P2xu}0lE9c%7)LBk}4`f?*b9Jv!@V2h$yQx((xJj>h``NByCF38x2?c3eg1n071<`^!T3N{AI$$Y`FwvFT%$+?r+$tUG>6iFhQ+y>a!Ph=6bQXjhNz4>Xp;tGIe}fvHdvzHeJJouC$g=AKpY846<byb+U!@1I_{OzY$?Dc&x|TtM?8tH51Af73zbMOCbaMBv-PoShSV<G-PE7RnH!TPG855c4BuBc&2Q26^45ic4m++oTYHRIzu_VWi?;DUaxzLd9i}O!Krlu6m_T}Sw_VPd?lsaa}~wpr<8=MmvcH+y^$8QM$)R;aV4^7v<u9GpwelWNv<*;j&cIGbMD0n8ZlH<Ie&<7F<q*L$1Yzji}R>W;@NYBG$C05yfEfmo5~}8yydl$d6RKVcaJ&+u}uDXPC=@GO4M}2D~ha`)CYo|Y4Xe4)3<NBM2hM!2!uy!&*f`KQ+<eH$Dq}bkmLA~6wuy4YS1J`Qb5=Psd0zs1cR0o-*xN^F(d#Yq7B>CP|VEO0Bofa|A5=DtW4q^f;55;Hp39s#BNfg=3w9re6R3dXkDS_m(vB_Q~)tVc#2m@kU6!)PhCTekHa!B)q)Al7_sBgU^Di#Vf9*lC`R>G6!>@;aK>2Y@a-j9Sc2-Dmxe`nEPYm?3nBE&_GZxAp^Zc<h|UDH0^-D`0=Tunb(nQWj$#5D9xo;UuM+SdzMC#);o#_V@fd8z<GVriZS4L8!LeF}pJ$hs^m=+VLsIblFI=y&EvKVhOD-iZOgPjD--(79hTday(9zu?JyLpf4`7t5C0$N$KX`AGjgn1$cZde(;-OelU;v^~oGJA8@<7`;ipqOn5Rrp@@0zXhiNk)ffo?S7d|yO^7!KZiz{iLlLCen_6y^@PYf2;PQUI|76~0b>9`q&DdOp4BO|&m3-_sHd`LAWAsGY1*>t8<>rSLfM!%m8Rcb5B)?_lY((P;bK{|l+t_I&r7qMmN}dF4m513Z4Zy(M2Nd8ZRH1&TqcspP4wwPP7OG!+aYp<7S1ga+xBh-xZ`ieqJMSqVsKBPv$9NtEyhmYMR<ac<`Zb~I=RHmB}ty^o{RHiM>5y%+dn!7pOh#sLbazCos8exVbha7yu#i7?pO_Bx8sMv3VxCm`zF!@e4+QOAuT*YI=2;Bwb4J$&K1otnX@W?g-vxCd(2wxiO#0klEILym`~*Qx3&yrm6L{XJR$Xuu3A9sre5h!!c}(hpdECg-`QxZz*{JJC@xdXk%+U(T=F8f`Ts`z?n)?_MAiI2%lkq`St3kkc9btZ4zG_)Z!e$-yIIlLnQg4y2o3k|7rEmHJ+FKgnmKm6Ipb1ValRi$Ah53d4Be<QYXnGx(e5M_gsq+T41=I$k+>PS=RB;8gG*q$l37')
_load_module('engine',
    'c-pO5ZExE+68`RA!P5d;sdbe04!Z~V>IKroEs9H%qDe0}7>2?~l+8vaRlOwf75(q~45@cJ-d@|FXcTcc9M0=ABgb)0L?N=ZR5CAQ$nHgw9Hg0!Wg^&8D3S3(YUPhcM=a*DSjA<+Qk@k{$LzWy3_y6z4%v0JK?EUBgKF`b#hG4@uHM!!av~4z{^|eSPd7e$C06`S>M~<8XOT$cjbV{&Sel7kWOpJOGpWL)jHFt!VkJhOOPSr~EP==(!WxTom>*{1PKx^=T#4|Omi%?Z4v5~$3+{J3krAgoe95KC3&SlFvB-o9L1zW@!~Bljh*)QWakZhFf^N+?{tj1MEk)#y9LE{a#aIx;Wl?4#2$)=(lekj4Flx(3qw1Y1*Xf4woT;>am2wr~1^%Vc$nx?-tzx;X8NG%CA<v6r^R^<9x?X;((z3u2??0TsetS9#j?Yg&zB{{MQ#N<5W~ZmY+0nb1GiJ`o(WUwQ;oW6$dGz58JsX1KqxbYY`_Js`GB`dxy11Y}PjzUdcNU}3C=xMi%vxK}mFDP4CBm46@p3W{*JB5N;AZ{_FZk<>uf=4<@B_V_a0%;@r_~zI8I)~Ib-&VZyp_)6|Fjx2tpv;TJxfJqHXM@q4#k~N1q&0N=RVni_(n1AZN>7<dhX{?QUIHm5O|kH7M|S+mN_;<R(cFFvap*MJS(QSmv5c|S{gH<BJ&Qvt2c2bK2Mz!#~T@DH#`^M70~ZiT~R!?$Ji6Cd_-oR`gC3P6;oXnRzA1~Oykap`+_~I7$H2C3c3%Zip0b8GArwizpyu%&U2&LOssVw7%sCE1uIjda-Et0M_h?GmZ3x#Y{o>cpkA3WUce%}sF)c8k=a77Si0KeGUN$NS@2uo*OJbSo1H_wkXfbv{R+|Ln$?D)^)NP_GUp72S~=rBP2;Q!WEN72BC0@(zoN_Wx~214xsKj^n9WXV;;DJrNZSpG#llBIboqnKr!Oj1W&%O3Sda;0T3!Sj!L#5-mx$tQ<AND%Z0+Y&akJ$GlU_hnK2g6Eg<OlbWWvWoXZAo@g9#q4j3u7r?A6i5%)|%}8(SkuCv^}ZhRC=gEaV;KGga~gc^2kXqKzKD$*sA#b^k;t*Lti~APyjc`NC?0e22~-vt_2?OO%6S-#p)J+)k`{lg3&`86@b`ZkpTwd)deO16>Kpr`{;zX0I>SX|ZW}(hq_H9$bp%r9GqBA`>0XpD()0xzE!SLFRUq?0)I7?ObAF@7iBBDP&?zI9O_2azcl7U39$T2=cg!u=POpl)3H;)Gzb?WOjV|_KY$Xdx`~PtwZ*Y-+%MG0mrT~CzU1#Bu(&Dhql4k5`OiX4085rVtfkTw3G_I!;@Si91?y5rJ$B}j%0;qPw31ijG}&w<RRgyD80Pmru2bMQCve_B2glLWgF|fNhWx-0jbYUG7alQ|1!r46no@wO86=AJ=54?%C_Yf>h%pAIYJ(W3CRy1i%^on+yf=0Ku%+8UI6*zemA_^97|rZJF(i(wwarJNNHsPeHh$w0&xmcGfXl!>z9ae6qI#Z$9VIiiSaASzP7|&%WDc>ZnJJ)=rp&+fCtnFh5l6Hp|D$gYqlf2x@S=)vF%ofG-p|<6y<rIXtm5`B#5idZjC;12C>OWg*L2VV&wP_SLZf8XjDjm8fKv)E`!~GXQ42d?Ck2qucaTg5m+n6Mxb0Ynd1}L$>te}D)wT`DBaZLUMFX$hhmG-r(R|-F1(#WAd<r<Rf5B=b==JPt2AO=!Z5IS0pVC#3^=vmCJw1Ubf{}%_uXVq3E1Nu1Y+l1>c!4F04F1qtSE*J)@Bmmf_SnLFOz|XSYuORhoPGSU?Ikjr1#oL`_ud1n)L1yx-V>Kxe-FXim#eqnn|4@zsj(f=S2oAc=HKGj0*RcucL;HM3t>SJ?2Pzys}5rgmsI~x-pKZZcXOx*lDDA1WejgZam2%$%cOyMs|6^zv)69)*gB9^ZvcM-b*>rn%SJ0BTH;FZbLp$0fPR8(Wyb)VfDemxB((wad)uhF_GlLn#Tu}bi1v@^S=BQ%%~4&%GfslPK6t?ua~yCS5S63EVA3&+qG@>ou+8OAO2A@?*P^<=Iz=x^JWe3^5faR&(5#T1}3(|WlG-Se(53tScW>4>h_abnd2?n??xV0JL6ux$Bn*vef#f3eqD#_i%V@F$ZNwI5JD=cUl;{E?`=V9`3AW44Unq~yE+o?Alg>LBWE?52Ht`S#6#*Hm@7Utit%>r>m#h~^0Q-0-vWJt25D6V1lp==$DUSWtC1Mil|4>ELI3}>>qj*jF|~z6VgDrrr%|hb$?Pb|bRo#XcKI1fI?6^}eyRqN*3huTGQ;GB@QFn%bqVSekSLzx-=n2tzO$QO0J^0c*XuExJ9Mh;MVnWa-j52O7DqPL$804*)$jNXLBA)rd$!7?DUwZX*<UJY-zK9C*jG#Fmr8yvg*zx(m_JR47%*vA8nE;df&-b;;~$X!@w(7kSo8cATwT)@w-Op;MECL7uhn8-Q?#x&{e%EJ234u)sMu|ly^H^T?=(M<VB3b~_(d(&mOgaR5ocGc*j)Zs+x^$L?qzo$wf^2#1|zUQTL<GZaxCkWk3?}ZJBxWJ6IpC(F!(cOXf;pDV0bJryMb@r^DH{R5s7Jw5VN*ppt&aorfD_9Y)5C{($3B*mJ;ioaKhV0Sq9t`+5`iQEZolGzKPm!mi8@kG-5q>ULPG-9t2keQVgOpO)z`HDX!<Q1u}d)VCvVHUYq{aLy+tHsbeN3^-(LpY@KbkPwPxht3m0x5ura<+#;`(P_dmm)hMk0_tW-ogQ^CSR8PRjimnmrq+F|f`h_-6j5r5)s%yE?Kx7qewPCSp#f8SG(_MmA+DJrPRH(#qn$PPCR|hTV0(PxUZ4Ezf2fZJY1G>H5sA0ZG!wrKfd~BW1(e3=;(D{Nq?~s7Kj;pytw{aRb6X+Zt5TX)8X!@E^wbLJSk+&T(m>lT%z!t@fNV#1dd^Z8EV>3JIHGYp)+4}YtBsZTHZbe#{mNicJlI#f<D>LjsCmz|Eh-u8bQW}Q&il%ez_&iOx>Nn)yKOO%GgTJ5M8UA?7*CjEgX*!hc!m_^?>`&`^1xW?9b*I%KFQ+~FVf~_$URu)0&YJj3-PB<cR`goBA*B`Cp89OZ(Bk(&tJ9r{ejhIX4p@8vh<*uTBjzraXD5X8(H`$b_%!3~cXHl-xZiAO-tF4Z+RvGEj5$Q_HY_UiL28@~2S~kwRA=%*#0|c{S<Q^C3dY}nmU=1~eBJ9@<eOQU53gEgCMCZ&GQHzU#yW{8G4#JmwYQ`D*M+3u1Tm|evxaXW{SATp-gA0iBKtA9g#x;X$LmN($jw$n637(7o&>}CXTK;lQq^CHy03gHZ0P-+kBV+3BF7sbzd>qkjM+iL-eWoLPaIZD`2')
_load_module('cascade',
    'c-p;MZFAek5&q6!af8f6U_!#On`x&^<QZC~Q?<6_NJ>2!mIFh;fkX`g2o99Yxax23vwL@VBPq+7X*d!I9B%jaefRd@IL@meOwy#<j>9}tRT(5%CBi_3K_takR4a+QG~A>?m0*InD)K5$N+}9i#(B9`BFgUwPzGynFt{pYIKfb;o+vZZPxECGdh5s&*Mx0_B}AeI1A)(-Oj9xa@p3kM>0eJTe-vW;TnM#Uiz*lEAWPyrjYc9&lR^YlJt9u0Z^suiAaJiQuBWg4v$Io%pIr|b@9w9C_w?=6NDo@P7->-Qr-gTR{_-KDA4QP{5LyF!@Z(P3y?r6hvVY5vq&XZojx&hMd@X!G-c%b1%NNPI$jeFuS(aB?=!1b7%Qov`D*`35!VVQd7GVH?MKsX3JZLgbmKM>gyp&LAb;_fI!R(*2^K1X~_4Mj$b|p@P>%5p=&76^N&fmSHpUZa_^z-)Yl<$&dDwT4EgEzD3)z6m(=JL%o3!JCm`hqdMo4tPRLy&ac(kg%lEKh>{#Ikg>d;#iAL<?K*A>o}gE3}{5wWg<M*T2xDX7Tp4tDj$h>Q~d#nXf6LscqUugZsf?5Xo5h84TK06Nu8gl4T;*kThK1O*G!dXP~60vB@l0O9gK!%dH?!+KRhXQb|<=p%kw4mYz6*p?xR(t2akOk91G?N(sehLV3{9wvaABhaSGXQo^u8>6XsF)VCy2{FibmKb~Bd8#y#YhiRZx5^w!j69qb5T>4Rvq+4d?Wl#mLN)TtcsRwF?t_nbk*s@jTcS;}-<l>EG?g{(I6Y(}FWSV4Br1Dm#%F}LKM}=~e8m#PIfszn{%*3lCi(JQdMssMwKcBvtEr#N`I2IIPGI3<rIqEtZ!=^H>+y-v+YzQkl`e}M(U@b{KSWqWf;73Ack>!+s^GyX5wUpp6#nv6#M{~!n<t#8wTSaetsQF$6%HJqV>OE%t!3`_KIz@bI<cacs4Gzp!RZv#yE~!?o^V8I6QS%xe`<h9~3J($~rK{J4Nm#kTH0p=E3OTTm3z-hY;0#+h>3%Q9y`+(KFc)+?KVIxi8@4SO&x~!}Y?3tc?~+LRMVZG*DqZv2HOvv5s3?+b*&99(b;T+#li%`eBC1W1$~j=J6Zl>gtc#Io-z~&{#CZ;DJ>j22_zpXUA=kgYoSt7z1fha+Q1au{^&|=^P*1~Qo^I9|KY?dZ5+%n(c38_mA+j4!d2eWc&$&lYI-(p~%3n7iSw<o@;ac3mW%4_nG-b9VpOfpPQrbHy(lf#!)9W26fkZ4cK`O7uc_b1yk`VJ+h62GBC!#V~DjH{OhF@_LgdYSMqd;63i}z;S3)Ss=5rowyNK-^PWFIA-9Y6c?`1mRQctzmKH_H{HYcF>r!GoRs7tHp=^j2bZ=v@R<Wx!2?Qfwu@sui+w0+uo?vkKCf(S<nxz|1naMWhW#v>Bi&KT&SHktMUP1xm?}P^ZBbI;qM8wMtTXoj_2)FlyGCAW+PmR+eN(=?@vV*%?k$lDVA}JB0gjhBYzcD=`(Zyc1{VfA@Lf6|2Z*jzBzpHaR{P6>Jy`BZp_u;)rrdxPqU2kgP4ik;@<~gKQ~@k!XWd6QC$4p&ywFB`cA~EWmMugj89_P+k+WVYz8gD5(rKV5hK6%72k$FShUsNgm~To;PxSfqJ|*2yH94%l0DXOK12!iaw@G!F@mwF3TDpY!PK&#+t5bbGAG|&9_0CXgdv-6f!HG2E)O;0BnS1QW(`i;xDJyGpiJR?M0PGVH#+DldchT64$neB~VRq3}~_w+y97?15lZn^+UFdx!bJv{6qr`#n+-W{KE+$7%m#!a!DJ4<rU@4>Mqv~3pLc@(V+o!1+04E25>lKLQ9H-5@ZIQcHvTv)8GbpAs{j(Dp?5`yUI<zA-~xU+4iZ#)za5;FOu8bNN!o?n?e$^ZsGCG&DNdkvWdeu43)XUZ^x(+;BJ&GZ)Kz_k9nG?%C+Snc;5-A9>{R_6wTfSx<zPlI}3~i95D4^1RHsB>>Zm#W$5*EWTh-SkDX6ps_wl{CaB&!6fbRvrF{a`EqzE$Af+MTu+K^udF3O<%8%AySS>z)cr6V@=ndA6S2t$VB7kODu}nJL11VJ;JLGpJ!C+|~St<|_y^|dg(&!ws$owIy?jkk)9?~hy(#7>~(16v?3A#VzkrJ}NB?Sy>-YaZE(ovg1UC4W=Y}d*iHWV^Go=(`w0C;4V=fy#xwrDlgd%IAti9T4_8!t3<h#yq2wN<+?Ch)r0uod)yd5<bl4pa_nkZR`7dmcuWSGRC;E+u(ao|JU+IuCi*=PVZOl*AalsLTsLLeZ0ilrr2FYBQ}V?R4F02kOW5!kszI=+HzSn;s^@mU-k9z_maCL@kK#xrJI-<TUlo^!)7A#p{>6KuyoL4D)T5g0{9u<lb7AOX;quqB`k_ZI$1hIJ6OPtkyOe30R`ML|ojjF)Hx&Hs!JVpm&4|X(>lAuJ?5-+HmIx>Db8e?ns7t8R_Q87P(eYLN2N10Z~-dQFyTx#)pimvJ=Y0ZbOfk=Ha|`%O$=zIqBL(zrJ24N?9NHul9tlz;*S(OAb52bqVxP%->^?U9=-Xc9#VwuLA6;cEkDu4(U;ewkH#G!Y^%{PaK-*2g_1Ir|X-@*#o3d(&;n-)9=q8p$QTq=)va<p|yjPQrt*Fqfu*fKO&X(H~ZKSQ8vZyy*7$Bkf{b{2;|vR2Denp=uv3B$~WN(sg;Yuj<KNf(Du@@38R#H?}f>zUMj@iA#dZ>NtUb;Kf8<SyPBtEP`F+C?UYBbbQZgF-S6VU#x8U`67}%dE{Lm4E)kP%B^TUEC=^T8gWM!aGlN_*>OASJMh|JMUdl38ZZhBWAiv15cQ=e-jDX$kfU!)XB&_Dx%#J$ni&{X_qQJ(3YOFd80E${56gs%y$Bj%+Tr&HL_kb}W;VmFjSBnTZd}0)pS3~+|{C}sanzuIGtxC;w+qBw{GzPn#M*iiRTIl3cgJsfl^m|iyg@t-7xg6a85K2vyA|w<3@p)wMxt^<CZ(^?)j#xE`Zj4W(W#*8_zVKret<gYqoY0z(`?)A<1@+lz%M#`aTvuYlg|4={745K3kG-@xR+}Ve+WA3B+G)3q&qn;F?XJrS4z&GAd(y(^)mDERY}Ro4q=0ZAo9Wr<_1VR_e`z;|{|{n%<m{ovT#YsI@u|rJ{*OVSsiL^O%hMOpu!op~%pD|9x77b&0!<%((RDrwtH0at8s`g^OFCY_`I7^O&^yDB_84tvK?%Cgc<*iCYkSI$^X_#}59_-4?>S%#A-;{*naFCqu7|bnY?$086~|C5yY4--e2g?yE7C1m$Z$Vy?Wo4KN+F#$%HP58#ky}1chDqjf{Y<PmX<d1{pJ)Wk`F9&n*JSzr8mEf1#z6TXDvbNYEK3Hc@rCnzAhh#+r0SPq2t0Pw6RpolfGGeLzRxl9Q(QKY=b{Jv_nGv)0<z%nm0z816BuIVgTQ`<~4A~zjQeE)$ex9&IcOFE2T@kI~gtaZnO_?&SumL8|&T~pDc_wg`kcww>3w)b4Dc_wub0?9=+ldRdG@9A?lHUJ=GPNY4T8OVp6wd+RcW8J&OC*2~sD;8{5#Pz)cvlQyI1`!kX+}<+o7dd#4_{orn)i*N2g~CBk?W(}=lmpI>!2XS>k{SX~+(cIz?sa0o11G_kbXuNitAjMDs0mM6ytPJ!?*%QbZ8-=S$y#%N8uY+C)YeowJ}IP_5Ob3%ud-6NjE=A*f$$F$2AFJ&Cl4H9B~O^L`}zvbvLi{m6rWEO5|jQp`Sp(wWQNR2yg#bUF^r0~(B_Ei4%$TX-&&9hK9)34c}ugPJ7DT@2*Y44r&KDRUNGrR313H_=A(9RS6nQ~_)$CVBVcf}26>Ddp&o3`-Xd9A-s4vx2q_F=wo*g-I)g@Az%a0HsdZA9mOv<JFYUK@cC&v+M8B-1L`kI8DjjYvyvY!E&UkF}aU9(sR<@jVVr-{3m@k?b|LM=}Rf{krw4NgvrESug6>3hdiJ)Lo$?9_2=H-(e9^sdqdPyp!fYIN@rGw$_V>UN<mDPycv(hWOiBOX#&=XIBV5Xj5Q`AC5;)M>rIC@~30(yODn90%qBX=S#NVcEfZzcYJPC=<v6k8)9)}BaVmmWs5k?gQ@|rwMX5u=z@XA`kwn2?TEdsGXekZs}h?RBX*>F;#zXiUJB693Irshbe2FdL%a_gMdL6}>G^Fyu6tXvg4?B!!yrj~(L7>rKl*j>(RGy;4Udh))1kq%FG)2)zT1>*=-ShdGp2<%n{a&W2YmP|_n1{3+DDw>_Lx-feH?v`Y|cdK_)F@#pns}7rW%{0xH&GyNgJ&2*G*ov+H-1iqoW}V>Vd#*UfbE+>{I~yI7R1o6F_@TRrytLlkVgFgWMW-3fs=LKMl6c$WA@%b$<izd0gRyUIu)WY<dGo?MlCCCT^f(rCscfPvFt!$`#%@&}Ei6ax||pT;phyRZSTkP&dfi8zpsH9DPF61n9HHNd9z&$?rE%IWp1E-*k?8O#sIM>rz&ALy#YFe;;IQxD}5kWQ8+ukh-brw-!Y6>XM#EM`+ZTABn`1o+zjqs;AWT$oD-$Y=uCluI08`QHz%_A<QQF#RGh+jncBwZyA`A8`$~>84c<aL3_3hyU+PxKQYJl#7(`|X~btmx{}&_&D$i22CApwjSIYJ8EJJel@tl6E~9B^JSKU>$G}NtUO0jVP)}9qmft17djT*zeYTGXsy$H{Pvn)m??*&CVKwu~#d(+f(T(c!_iU3T(6EjhgI39+g8@b0hq@G`@wqYhMX#vroJ-o0X&0-lnl!4eV?2mbGm7BPu`4tg!0nL#Ts)QIzwXN#kxer-WE-%H8-#1z4F``wY{6=%K`ZOHO`8It<H6n`ry$ED+aKkGn(N*4(R^wSYp{mrhu|#R^+LqU=NB>%4f__P&(WT(Gw*Xa=~;4Fcs$%?1LIGOJ@+83#9KgmXm@@`o()iM*y<ONf7pZVtksNkAUa2RG;z+l?yZ7>F5h;Bkzm7Gcjwp1;PYJ^4cwlTeo!4`i28Mr;oyISE3!2')
_load_module('charts',
    'c-qB%>v9@dw&s7HA}1^A6xl`?(8ZFf@Cn&gReQ!|J8V~1bT9-?AQ5?tfF?l_rB=lJng^JfpYtB`e;%cuWWKf5-aGfs8_36f#@%H@lKZ~)x?g<Xe?MESXIpQ$iD%<zm3WiI%3Dt(@AudAF&c%*+FOQKQPQl{-pwO#xQef)>xOp|&f;;nj>g^ye_t(D@hF_(%~`ZwM_zq6+e8g-u?pu`_&5C9CTw`yXf|8iHoR+eH(!U1+SMwG=IAP3pjE?LMdQGW6K|8C*XSl%ZEvU13eA&+7kWvwilfB)5=G0zi`R)aTFe%kmA9D7yEU3+)4T9Sn`FJX_SC}G(e-kM8Dg3%?tm7z-Yyqct8h8pHoU7<Jodu**qbiUjhC#qv#42n`{LaDxL!r!^(<a{*XYt4ufkhuokZSkyq<cWKjX`F)P1{{N1s1qt(cWZeV{`<jvBmK^L@WISz%g(!DO@EtfIldi?5f9)f!{Z7wd2xFXl<Drk-7g>#6xN-&`-ZUYL0ErGB);gz*6XUyjW)UT~AwHCPP)EgG%)jjKiGjd;Ng<AuyfJxw-4`jmKP3SXjuepsu$e*0g%uIGQ(o^;L*pZWBC(BUU1!)Kk-mS6kj!|PZ4Ac`jK$+2I1d-0dQ@`Ki-6CQ<r?dNxIKhcBN^L4apct3mu+(h1QuYYKG9~Q&KdeQLy9L;W`HDIaXU9948hQkl%$pIby#IL=-cysyb(<S=o`QLSppN*rI-@pKqqi3B%`Pga=PtT6zX(v2s;c3lF|IqB7O~R3S_cUxj<Buod(J1Qh$7pnPa`epa*J{|Jrar=?=ikPDA46X)nzL}b*sPnM)Ngh9-W|uIb)83>EavL#B)pDi+b%5~Yl;7ey6sMbVRzNV9tJYIWw?x1gW;7t_iv~1I>KaV@AFUj>utF0s_l?2*7154sWHvyGT<{kAe~5{hP(^!;zZt}D<Ch>88*CGJdf0v-;LYj<M9xq{t>Mf^h5XOaF)=W-r$yntE+h4{j|bmw|80QGy0Nree6qu`+yGUL9SPNIE&`pBQ>jS`K+=Nux7cs8iw^&gZ~%!`^^p54Y#c8H=3=9uSRDSFbjv#Os0_A`r%>)ESX(JwtMe!AfN`HML>(=%)r@|WskP4TMx0^aM^7&JEx6W5V)}097mIIGh5T;lj}a<6+Hn+*J|GZ(*buXgqnB<jJuNXI`ZN<e-42Nz0ovW0ZY?&5CI%6V@>*sfxUG&B)s|Y)5R}zKks=`{)b;b4c=aU^3Of%zVe^%fbMatZx->&8%NjZs^QI}b=vIRCATscQ#Zp)-V-7^qv^qBDeu3$`1JD6gWukB3w^=mr;A@cTwcE7A2e!^AAY@f`}*g1Z{#NjRroL8e=O+f=hts9-l&cQZ^-lCFW<Zwym|Lg+Gtc{2C;t14wC+)aE|)v{hN!opVA-Cj>5y?scCod{^I59Pk(jWJ=AJ1-@SSF;bXe@pWc1Ccr(CO;!Qr5o;i+wBlC*vw)GaiyD#x7ow40%$y*<Pd-3tN4?kbLyd0Q~SG}t5Zm+LjzZ`tJ`0&f6HA!<Y`ByLBS{>3U=~pg(fB$0e`t5(deEI41ySM2(a%TN>>kjONn&nt8RR4<R1A&gRmtI_aye!zBx4*w~E`fsc-`^Dg&HL9c3*hxbd^L-b#JLm-Fqxt7-YuDj;1@>2@p04^xOj8%;_^)iT+ms2Z=<ze3=sVD8khxluKw;4ywV~e=4`VJ{A%d<9lRbc=`tL}>+NnB@h^xM9DDU!Zii*8S0V8GI5Um|FaEFLJf19OW4nQ00yG3JMepSxho1b)3t&ECps=BS7I>^-GwX8zL<UUXpc{Je>GGF%A6~z_c!T56%*+#FW}cnCI{f*R`H!=cllF_3nn5`^J?4)WtygF5HgP32AaidZEJuA3U!4<2@^gH(Ay%2WfOBxM;IEjL@@K;PA3zAedk@DMdNqxRp+Cohi98$~w*v3rdD`W<EY0^nQO{mD1c?MUJ_W=72WSy^exX}L8^ILI??e=c&M@I<67S0tF}`YUmLxRj+1FBnY?zmIbhqwK{GW!;@A>J&Pfv%>u?2VC7XAw7qbbqFSu_FAdRq{@vuA|_c&lGsFP56V8xCV21M=sFutMq)aq|sf1g;n3sO#T(8yt5W+54t=3!d++dvXNXrQ62z*4?ucY()2{6*SbwcIBV6txe{!i6jXTn05Urtw&E9n+X<%SJ-a0I=p<fh=BiIMY!~H+EWD)%hh5M&#<+C?xa4RoI^Bdz6#gj&nr;!hLWGo!8Rr99$=#H087CRLco|t<8yDlS<a#!LsYZbBo4S96upnpXJzk~z|^Y{jFGn@@r<Y4^j@k9qs2V{kebMk-e(!%v;K{+QaI1Sn6T(FQaw=Y_=>n2VrSGgnEA&O{skf!{fcdKRtAKzj^~@GmOfyiv+D`9ZDI~}JZr8Za9X3N?(^-(g$2mz8{TX6gLJ%Pz}!?<Pe>M3OLy_A8IH#Tpeb~Rg?t37197SD%<HZ@p7i`zz$YL)fDwE{clbERS$75F>$x$jiP;D^^FC)#0CUw0kivD!A{!8M$Lndg(>$VG(i4xse0!Z@o>zdT>(k%9-dfsLK0#^fC*b18eg=eS7wD=IlfU(I<MFM`HIUiTR?U;yW`wI$*Hdpb+o!=E-S9=%d~(<S{(gJjXtpO0KLHD^!skA)bJ1?%vH#Ok^-kJj;M`3MN2|LQ)QH<Y`1(I71zQt89?#|O^G9B1!Nnhji6R4)H{PWK$DLN?oz2dJGzzl!IOiF-1PnVLlhTNqU52A6KY;iH4Z|>6-$L`_t#23HQ8e1DV~~x6#E^vbJ@ndo3Mm87nvjksoNoa}+nU@V?{*rl@dExzl<bmV?z~i*b|~ybENU2LDzHyL>41@j{`KH_O^~@F=k%)iV!uxFUeF}Qi(AZk!EXwiz{rQY`OJfVrZEi{<<%8`6_9$!X0DogJNaKw&WMS$!+#O@%8I)7PrkZG=>sJI;>`iwf2Q_|uiMdw8c7raXqRG@5^P%A4@cc~?-W|fGFTc%<=Lzf1eHZj8P47ysS}_$7mGA%JCH@TD+tdW3oq@!4VeWPbP%Xr;tN2kD$`*-yBUovpNa?XXW@K(5KSiW2+YA~%eM(XsL5KgVc(i-J>OA|V{QmfY9Kr9)X1V`U8X&h@$e0cFD@9t2*O1p6!peHixU+|!u06XZxZi5h4qIZ9U~RQ^&ovi{h@d!mE&f)q<`j&7!@rC^5Ua9-%W#4u;%{y8JM+TRiLsJl+np735w^FMb}Th#7lIOOc%F`O=MkH5ImYa(DUR4?=w%imAo;9gn16=-ujK*bocl;vuM%BgY6Hybu%L<nanN*&GllyO71LUnY)2$UpX?(n9nB5`W`CgPoKBK7!77hWZ47)y^5>kC>*?Y6Fk1+Vj6k5a@P&YYdNw#7K*idUYo44#p^UXcHc_Q7Mb4ZR9(2Nrl^{LWHm<Kp>=>})QNB3Sf%cB24@1;$ac5)*rL<oeYA!jF9-qE{r$+PrkKpzdG!@x9N^z5&=c*SfAuXC-rT)|CHJkG7q>vSOMeBA=4MN;NuFEHh_Hf$AWeg&O=gR5O}DwHz=jX7-)~-rclAL24zfZ&q-{v1Y!dADNLof$f5M@)POv%rSawM0x1Vc&$L($1{r5xf`@brLnJnWkQ6l<&kH2U&{n;oy3@0UOdU@5bn%%Z)tOOYbA$}lp3rC~^%g;@1o-N!naIn1qYJ4(LCUlKUr1!~e8_%x>qFApdYZy6|s7`&kvby&tvXv_EJeRZZ{?5V;jwUbT$RE>!Z=q2Okv)lY>4VL3@2-+1jG}`{yds`k#C>krkPiC0d-!9qxCXnvfOy#TlszY-h&pW*H3aP-dNWu|if2p8nzdORX}e0qm=|ov_HJ=_t4T;K2F$xS5weIzcUT~_5X#P>gcx-wbRLOVfawWa!U^QQ#1IqeKdfQPo&E6lAI8ya9sUro@UURbY&a8}&r>!qi2#spJq-_ahZdEGi#tn~##`-i*G8nEWeH{rq%Y@G>T|NF>+S>GkWd??wdn*##}z3($UJ9_0z;DYCuaolYPFVzq$TtIjZEQ~|AKAd%vU99qeM^&w~3OLcrY>=xx&s2cY%(*)ocl$%&M-0@j;@gG<^kvN(4_b8;wig{-?#BXn-TY8!2oMs<*x|f|pALT};pC6BF{n59I|QqEuUyu&#(t+(6-tL41knBd`@ocuY`0R$>4jAD8dylV&h+PveHY2LK@aKcjV0N~VOh4nBj8pQp`%(~9<sX2`138-@5ucj~-F(<B*{6kd8q_~7(Lp66~Icl<<pUOlhh-*`{cx0~(n!GoJNw39_krp3UkAR5=}ymq|>PrRGJU50wzecYZ{ygx1R#{0=@Ic$RFh${E&NxEs6SzRwU947UfAirwGQ3(7A7vZP<E4XfkV0h=_`fL&W$RMsCOk+Gy(5|1!S9+0vUq7WUX}^3S^iOIx7^M)U>iKl2Sf--tB-C>Qxq5P2yWVv?ulLsC?9&in|07=3<pwfX1Z4o-_nzeOa&O3e4XwV+wJz(9F(f{tozaj^ft1w@!9vh<=p1_Vf#CFs!DxKS`ity+udi8-*<!J>5DeZVTqaIFYJlfnD+SX8?lgE`|8}7EDP{LmhcqX?vE-i9<fi~<+0z3IcX$kbhB_ly>EO)(-}&EKg>qWx9-}y3G`bo#%w+yV%V>21y}#?+{?g_If((g>3<x51XTyd}zI6L#>-e2ofeS<Bky>L;X+WNNZk}dN`I%1jG{MqNr#t32t>q`j?W_q(ubP#xCR(hvdJz_=tW*~?<E}M#n0&r~lS^HEY{aD5^rVsF-^GKYecU+eG@czbSU&bOJKxTV%8S(;{$t@d-Xz8)M&qfjB8c?QasfpuTa7IL8a&UshZMLP@i?=135JARZ4~pBRXOMxwwfoFuHO>n=ga13(Cej?Fhe%`{Zd65aP9Z^cZ_BUzuHngF1Zjcj}S2NaxANesFD*|2wqaAN7xUh=jIcW`wE&YT+)WfO4?DmnCAeD08Q@>W3UaTH`??S-1N|I-`T?a20Q)O&{eLeG;S{aLPd+iC$l`NOq5{$me}{FB#LJ}nix(_D|#x?zuI$Az}!3zD&^4$%h;Ozq@%~lE1K)w(_udpoOJduQg=yG$6@nn@0C-~hVZW31Ti5SUiS$Nl~VUgwHzH4oJAM6`YPm{uJo;fY&mW}JIYzJGJjleuFmmsL;nZsbzt1emf^VD*>k}{lAbW1545Y0{L^y7T#7~}TGhcPfcCO4N{qG_Ue#6ko(N>=JNg}rCTn&RUd-XIw_dDL`;SNs(fCTUCmG3rFiNb@djthxM3!R3$Dbdx`@wn5<r=$Q;&S%|mtUxf=04N+bNkM>rVdwOrL-X*gjP33BT#xQ_pYtJoSflAT3yB0Zrkcp$?n}j5QkR*nfCe9)-NC$#(T)ztxm&BRT35gG!kU$;LyT8D2}OeQSk0w%c2g<isS=Uvu*KG&{@iKl`Sbh{bAHTJsz9sr;{hcaOq{KHq*G+uMP6(LF+==6&6SR9XE&8<1Xhh*Tu$Kz$-u}dfy%N^-Xb$+QhHNEvJFn6u^m5|7hWl)FpY1=9JE|zU`XV8@o@}2F}X!P0wS%TkEQ%8usrggF{+E*46lXberAHR(?0t)d8|4&y<wsS16SD?e@t($6v{|EjrFY6%IwuTI5i4LKd2G7Q*tHmYGeIyO)5auhgsE9xpN#E}qaf*cQ1vyCc%GR<M&n!*V)4<}acn6({O#3VTAV9FeQ&iZVK6Pk4hI^|w3H%d#s}+uGD>uyDP=j6>C9h@3v#_&Mvolr9WP$9rDVIr)yKcR${7_e+73V=2ls!$w1?wZg7<N2(VtQFOkEu0mLmO%u|uQimg@5_`(@?<vvAKx^$p8+{=3St4Sz_D(yA!<|%2v#(&PPW@pmJxoJ+fx@K=eqChBDt;}yWn}-#^qN|a#XMHnr}a{<OES{AU8W{)Wy8z#X8oS)jZO64r7_W`t!(T3gPbQU6U3L$*^!--&!0#ySUzn>0BT_cr_J=NT&9P*vDh8LT>?qyx4Y6>AEk_@2a2l^y)-=#M##}unszjnIJCLCyKztH+4{!gt!EnbEu~+!GX*6Ty{R{<y4#^kb-F9C9LChrRRStc57P|=@hC;w*u8#^IR>v~O=9FHt1c)o;9$5N;6}v|A-4q{SYM*;ZvQLKb>dMC_BChxIrYZ{mKwo+#Zei+$q8w~Jv}?(nPB<_?q^X~nKs4~NWu}kRX$^?pW(W@NxWY!-nXCPuMYin$Pr^qlW!vSNTGm0TdU6yIcbg-WW`q$b|qS^x=($P_4yY}sqOvW|Knxc!^=H5ywvDTbJ3l2s1t1`-{EDFHb2zO52?90YUVv)`kHJ}lOvz~7g?hKfa53qCMkpiM9f{+1CX_Lba0k}CNEn<Rb5)BVUK87K_01pPl;=f>>)9CyoXCte-dg~(tLOfrAX_EDVuM>xW^6pJT)fe?I1m!CTZXYj2IH-Ly#IW%e`jv?lL^QWfuu~j$<}+TfQ8R(4#=_)&uDEiPBSdwt3vkdP(oloM?-Aj&Ic}k5Y97llvaL6_oXa75qy1|6J6+ZBqY2K0N`Wm~OoS2r+wWOF)r}G<Nicc97QC&kvq*y<(QbWaR_>s5zPIcs!m(e!g|eUli$h+U;s*0oKZGjaJU~6*%{xuiH;Ax1V=}ecT3SNh!(N^cDP(YzVge?!`X<!zq0yomSS|mF{wSKz&!0n(nh~rWP;?)Sx-<tXkEUQ-Gz3@e6|BpDsrjrh66P7=fI9L!t;84^Pneh=3JAmY{Jswf3>?l~yEp99e=#yHzF~h?qfWE#r~r)rBDr?4Z%YFif^Gt2eZmrXrVu65(d2OtNR31*tsR9ksh|s7Q(5iISkma@J~S2N(x-*|RMJyG?pO2-wf1y~7)@sL!JNpz#d%c}z#zFOeNIg&iQIeowxn%w1xGC<S&7fCQqM3DduaVBH9@_PFq00`ZNQ#N_Z`ykiv}Yi8I5n<8O0Pyr-R`HaDPDbL3$@>E1sT+G4&ef>NIQ7*_Y-T1A-KY99ssLSK%Su`y4qYP55|Feo-t8uT{))ei6_1hQQ7Hq?BAH^B4WFKCeQ>w#NF?if|xU99c{=?IXehjH4mHp_v+4^3n?MPEk#^M{?ZDZR@m!S_f=<gVzfS!H@p?t*2rSQJ*(Yb`--%Ss);zULz;}VAs5r>vT9FEFemUro>h*UVCbbdbA(022vM9&iRme<};7+e9e`*#J^aA3_Z;L6uXMH1Z#>Vyg(&O^xv&RClnj1I8s=X5U&J&^tO6Yf;Vr1qFYSD#`yW~{?&IFZ@k_VAyhNZid*51sXaW2~xwgWUL$^j03hS@CfY*E0~*u3Ykz7bQJs*An-a5*op2J!snq{&_#oJ(?B-o`{7|io<Eh)T41j=mhc#Y_2!LyHHva@{HpS!C%MW^@7~zL@C85!mDUVLV^StXUJ7<E4fxAOj*44=2sLnq}E!WE-3K~Vum8SC#}t!VAlLt9T3ZUz^JSypQ5YaM>V04LXs$2U}e(eU|I2EZ1oB?VL0N&Se|vNXWb8NNTT<F=1=;kr&dA)wKLNQPJ1ifI)0gF_D3{ag{)T6-I0czckbNYOSK<EG$cpI#k^rO1H-Kr=2Y&Utt-p3T^;b=1e#lKQ$bH%xm-Mu&id2!F8^`~5msd)koZ5oA*{qvKfbwufGcSJ!{x`z4}W?0`h#ksl@VPvzNJl|P$JUqkRLtEy0|eSYT^V&b@%6n2QLa(8oSUCksF{NG|9F!59=-M<VOv3)Oulm;#g%~3G#jFe)J;y5<q3X>M{M_=GUYTfbyn^bV{(j)rry44xpSoNn9L9B6Ew3Eqlr|k>gg`-`aGp)D%|xC&tAt_b$vE^elZjFryEQW8MAeT#qWjjt$QWSntK&_e>|OXF<lBE){ZPMYvN1rZx71K+SXj0zht8ayfc!*4pVyXj!QQR_MSe97Fk-t1kEwTb;CacLIjx!zb#7ICBFFgR9k&;ed8dW7oZo(EWqab!)z^<_kv`1EOb}>v@uT3yR@8Wb92qN3RdJ3h>@u{CY_vUR~8$UDvIv*+Zd(=@U@OHSg9_=%;Xx&9%Qz=#i!+OSI<=KwBON97>bW(Ru(KY^1lF=?d6NR{mQ=<s2Cdq*=qWCSJgu`JV(U0li``shx^MF#{JhVr?O@s@%dF;DG^Ek-J98EM)EwEa--@R6&RIMfA!tx*P|QHiq6WeBsn$<(^@42JECk5JJb5o)qm{podmq<p?%GlQ$9Qg&g{IU<7qSV8=iwUl;@d-pl$uvO2{2CSAEV$xJ192yE!#S=r-q?}!#KE3w6^o{;!I;Yr^;>+x!_WO-cyCvv4hAIF;GWIecQD6+&RpofOIFbm&dSuj{n$TI?Gy<(0B8{vfAJJ)1|{akwgsjCJ#&-yIO<6_&jQ4|mgggZtiy#-I!C}epcEGOf2%x&As@5Jz^GH6$3mntN%A-z@8fEXR%wpQ2^W0tM2D1!}^e9Y97%ws-KhN7+QD(d85V;fLc)EyG10^j;*Eb0jr_d>D>CE^<-BthbsTf|3~A_DX{P`;9g$bsFPj`Q@0aj2TnbFXu({A)S46kd4N=^N)B=AHLsKnge_VK?M4Z&BUC(B4m7ArgW2FP`(m^R7Yt2by(eU(q^3#FOsf33Ob6zPRyNs5{G9ti`F*9aSAP@-%^RC6H6<fYX{dKeOTm+MiYQx32%nxAf#8JG`b;&hjqa3^4&&WKaELu?$^m)OW%NHp49ERh)}rb4}QYUf0M7pVQfn*UdQvO3fhEV%j!?B({qJxBw;)EI|7v(Vl`%2$F&(hUAt(W)k=t?vK}k=*+qGA003!qi(zCD;qDz%qy=G9N6Z%Nc++}%{Za)9U)hz=}l3>iJ~}G!x8o9Sol61>*&}Kg*b`eDifgxwX7snpg%4M$+Oe~zW5|@++liuQe}ZV1bHrqlMoqq>}!}x1}W#E@t*<ITd}EZnIR$kLkRjhi<{viP~UC?uzVf1qMm2=uH2bSyxThP`nyKpYU<_I5l^!gdzrPXcoT9y+p<6XvACdZ*~{+Ojy*=otkX$28C5!56h%1~c#P4mT*<Cn@vf*XJGYX)Y&a&3cBO8SYT6oZsceDitziDfij!>47NefcW_I<Exl0+;{`uRCExxk1_^NP=qf=z^JoR^b{Z(#nrMFMn3JBY@4ha)nZF5<l_VL((){HlpwPqgKT_NAlF+Q*sB9TW=?)jk78~LrA_axD#b33(6LXmi&%#im*mzrpiyFh5ML~o8(6dPnl5-K234NW(n6j8@k{$OqhuId0BMf3nXD$lQT=aANQa;7lvK%IIic-WxOV6^4Ki^(^r%a#}K?g(~<<Uh;20B&JDrO<x5dGvtz`)a+XW%pML@^ud+b5aLl@e6_sW}~^R1_X=)nFM?4`dbaA0R@!bu^+<Lz;3peU0%cl=xP*v+R`U%J?#PZo&MSK4c_iRl*O*MIwhnrb01|qhl^(E`k3FT#A>JJQl_^wbziow8Xw&r-mit1$g#eqm!05XXJ-}uo@yV+OR>~NmT0@L<JxgKgi$n#*d{-O{ARIH`nK+1A&Cc)E;TcBUi-E{_ILo}`7n&BPy2yc7R1EHUE=z?!wFjtyeD)KaB-8baI7u?t37B)DNr$1-vgd(v@gow1EnV>CA(3v8m+qn85NR5DorR!DJw?g1SKOu^>abM#X?4*puxO3=>XC=>>SpFqznz|e4trNGTGVENW<fAOt;i$5{wHl=N+pud)y&iChk;LA&Q26Uh<bFTLP_Z(MweseG(1~NV4)qx#P#95b`eR;;>^(rYHNV?DA4ZMkon{-gXMb1SF#ddczh8Bod4daP91@9yU|T3<U-0n)rCJ2n`k#Gi#ZMSm+=PF>5sl^xB=){sJ<FEr95+5{$uY)6@vYIA@QovSlgjDZ4T83&x4iee1tw?+f?DdO^&VR+_fdPgzSsoti~FTK;u!%(iRp$=(vE0I^~%pRlWx=+E?-iRM|o;1@f<JxM*_j58HaC54NAL9cmhWu>!KLBQ&n>k_}y)h~OWq!Th^AHpz(7}ex&t93mybsWD2`idKuY_Es7JUw5TA$c1YU)27ohX)I26=jnaU(7Bc7o%b~9nZ5}0#us>Fj*LUW<`Tx51LtRu&;hUXPqgVYEYiJOTvA*iLKyQNZm5*>1Q9bG1I+RJ1`t>ZX*k6>OpF((?%K0X^vR?9bMurP?7i=vb9ZtgrJa)4AYvd!SdDp@5i2G6xyRtE=^L;?O}s6>i7^m#ICG<09Vkj^1iH#BZ(6TtwdMnX}ka6e1Fz|@T;ckOMvy=-}TZSynp=n|Kav|vR@xoi%$Q6#AoN(;Xb`6mGBd%<xxMCzo}bzKe=5WTQBSwBkN~lrDiQ8iR4hI+?Uxl!wNBNwkb<sWp&dqJ#_U4dBm7B?Gn}(>aYZ?s9c4(7b<eDd<~Tfp7b;j;^49PtS?R(q$aHlUn+8xY%#`8>9cpLf+J3yBmth42fKW_c6AM1>Z71Y2y-gtd&P#ftqpZuph(%<6x~doGcVoJf(<weq}Y#LQzV~tELS{4CVjW!TopTnz9M5p+a+U_mW4un4P3JNRW7M_a6KB+db|FwZB<ewO_0WySLaA$xG8nT^{nl&oE+()oeixJwo1KbowFsGUJGP2AFlqwJcPB?|Ex6eXUC1wr0~isjugCf6365j*Xa-oAy@E;ci3`(&2@$&2RJyx9kVxFyPdkjS$X6~h?<EKTl6e-fxD52M>p8fETx^5Z41wmwfgZNWCQd$k7PKP!^_;Rmotj-Lr!B5)iuXj7MyK$=6P|In*!NUQLXDeeC0|U$bQAhQzVyWnVJ2IS@BM~(_2(1OSWD_iKMUTH4k~cq|87_D%0jy_%8iNx-R{S;y-^jc3{gw2cIL+4b=T#{XjigYYmj@f%hSCJw$Y$>DI!IpRkU~G3Sem@7y;YKl^wZ$$&-PMp-|j+?%PdQ4;KmE{YpkE_57)>_|ru4$Ua;U^yYN&>32ZRq6<gST#3N6(F+CQgb!emzO^rcPSFhvJO-2PJe$t9PcYamUj6kGw;WYpKx*82f40^WqZ`i&!z<xwdmSxf9mogTN&^kTBhU*EerY)<1lSMeGw+BQ4rE&{aU?LSGXi61X8jv4tq=-Pifz~;<X=5u83M)^6rZv113W9?PPrRxM&|XhNs@#hlj1kUjEsIRZx7Hli#ode0Fja!8a*sQbJN3t=TlXQ*y6zv<_#>X{hsmlFLu$m?;W=6vRP^#nM*I8Ge8|(*I5&L39B(Cc-OqqWIHZd`_8MI+Q~AL^7?#te7V*050;GS&H8Ge)Z6}zrue*{Kqq*Jcza0#fQs_!HYM)U2^F|RqshJ3m0fUM%Iu)yH#fxSF7OZ^Cv?L-$wB6p{$>9TE;RlC&>r;ncIB^nw3(R?0Dl5vxRd4FxZrk?1-GJE=~}S15_e|vO14Hk(RENBa&^MfJc4jE=Ey2ljhK$v{iCDepA+lVwp1tJe6TakElUYS$(Fm){NWFoV=w>Qd#3PwasLotrfdP>4qJ;VC)RT7(jd0o3k!qXg*$3W?6W2tYdP36L)wyFuwRY(f3pG0B=aiJyqO>Xd;*$yMTrXy8^k95~x&;f=^y5q{?WzQ%+ccDdQBwF;(aDD2Kbk>Uf<4!D&XQtfP13GihMHaJtuPyoG_NFa=$RaZDy+Ai!%x|HjE;?z)WYEUk(&0Fy%whfVS&gr+8FA|mi_n@G#l3N*RVZuj!J3WDbNTd@i7qXtW}+=)iUbLB;sLTvg9cA1+6<sNo53j&fZcc$F!WI&rM;o6)Gz3`nQ5;_;mL2hocGE3u=^ULEfLWB{sgAw}zfKyY_KGxU{oH`Ubwm;ka*lEt&<Tkfb;KymM`;^&|ojJGH%?sxA5;veVb!sNNR-~?{LnbDS`susz<y=O@wepXO3NYzBR=NZey5G|zWtCDYD5T^hjjgA5*D4BB!U8aVZ`XHfINyqEJsDIVl$h9sDas95W(&yJ1kzGZY+xwSD(9*{;V^@Y!JxRM#W2++aYkjusQt3llR|q3^P8;~wO_TUudW)kclD^l<KPk9J+g`vok~dssZ?EAD{$8B;y*HOh(d+#DZW@mdG_Q(RVtH5s7eZ#o#l^Dg1klr$`DE<z?kh%7Gd3|mY$_ZaZ`zw7v}pKPL#0dU6~(KX}#SX^KX^$<^s$E-Jq(BK~6zA7hUR6iK?`u6(6YNR3jiY_Fe=yi^@bXiECDw5E~$DB{P(okpK-LD+!h3n{q@P6e}d&g5Id^q;xQ+PNS4X%tbIqizw2T@B{S9nq41l6@%t!^aVF@F#XgSLa}8j&~l*(hhsMOX*G&lZo+jvDX%%93}<ep^1Uf!B?WYCpJfXm48CIp`_ke)R@<mR9K{L8C?RKAF}V?9B9i^fNLpnooH$jt&{-MxtilypVR67CLkk$s#+1;NLnN)ZPbuF(p`zIKkSZw<ZQ8#sq+ZxJE)2;9U8Vj=@J(wxa^K}1@{4&?TIA7k-Evd5?or+8^mxybGg<$32DzMi$w^GfaX@LBN_W%0de2Oc1=TUFESG7$pCW&XeBmtFCF`)QzWndnlg`;8J0I%ubjMXGGWXa-0rTwsl~$Te6O}#VL}iY4+mwRNR;A8Yq<%~_YP<NgF1dqP&#b0A9sXA;9Qi)nX6Eo~oJ?2o#2MA|f1~Uw-p46at_9W9--gqb_uKU<God3O2|a+W=I*7zoY|??KD>MPiO|z(0aKS&+K~4rr?#ozxoRf0`y~9`1*urziA<oHLsT1MH~?;hz$1(cdg@|T?v#K^6d4Ay_6;WdIgVyy8Cp0D`m6<g{=!b}4bIXA%suDoFrz7OCBAs^IJJ+^G|mf0qjRD4BgRtYE@X3tnz9z<LA;>e?<&u#AZzE~r^?D9zE>3ImTsYC5xIElzDf9DK)8Z`P2IAx9i*6>%f&1cG0_QMVN}%ArA4+!90fM<@%s5a{<54EXh(Xq@V=?S5sw4+XFTbrDH`<zZ~~-uotp{h$yl0ltTMwrT&t;|;rTuO%J@x~@$_u2?b(<&uGNetJ{|q}{jKuVy4A6((8B1cIX*kel%rsm`btZR!xCGc1K|zgacZYC;Lchb{*f3S29>Pt25Dd}QPYkeQ~Jh+H&9GfSGR3a_Bhtr*Zp(fL1Xk{lN0enw)RPlp@PD>wi4Olup(c)?*_isvxsm;pRf?5+Z%j@^@X&ry&lJ=;^v=CP9jc**^{hKz#il14EeR?(cv*aIvXCI408d<`2B=`kD`+yQoU1?w)7hww$C~drLJ_Ydhso9P+2KVoz#}NLBcz^Y$YytV&6?J{gqAbkx3D$ioFsWmFbPLV+_Dp78c4XO%^*@AFLM#5^h54q5Ds^)`><zl&iwRJ{tKbMdiCW6$jRchiWgWMf35idfvpUHND@7gZs>j{*0Vq2JY^WxKfrPg#wlB=HVeAPH?s5o=CfC>J3wLJ%kuac&Uo>N}azt+2=f}cqoCU1cUSzk>b@CZ^d$o%7+<<^PuTW#ulGex)+pbMDv^ySW5lS&z!$riWOtYhA&ke;3MV9T4i%=(8ZHNJUQwhcj6{a;vw<XjG-+>H#E|Hg^biLQIg=<7rwbl(LRor>nSU*`JmlcBGt1AiKcd{N#Nv%<&9QXolFL@@$(drb6((l^7IO=huI?OyjSGt&6DO9YIIAR!N1YCU^*4epf{+Rm&$yrR-uE`?R%rD&{2GPYCh-CeZmOVwh6&D`<AuB2o~cazWMdg2Gw`%P@qc_x!bztZrvT(_NZ}RTU(=*oxa~%1=m4xW7YFTx5QIlmiHw{lN!*l{gPqHj=N<wIXj72Ql>)B>Q$BVh5M#;tK1N4@hp&kF`n9c%8tv2HVeVbh92@CnKDWTN*<;rvbo4u{t!s!6*TlYyMUI9aiOw3Rkc@DMpYM81(?2*D=gL-mM<h*5pnJ!7m|I2{Z9~J3mp=!JK0o-+mdUK96j+;`P1V%-zj57Po``v0|0YQ{wa`4pukkEO{@>m6s4IMZqTKn1gf&4AOOMz!n5@)_?{@p)7K~+<NQDHI+MW6?<<kHAhM)XmCsk+%V%KF+99Tlh22prR<YFE*u`g1GLmhC3AEaMo)m#KoeYeYl;QuGK`VtZF6soDpwmDTA?$Z`=wj*;`V!<Deg~7>98#C}@nEz;3M^CML^0z;2zVO#+ImEkmQBc&WZH?y;!O6NPEZmS!!D&7S+dJUuPP))JW$mYN41!3kEcQ9m(^3U;?~JoeoZ^m!4Dn%<uJ(f&-^9!LG~%&%GqkCazW(ZBI0I8(WL!cXr%rY9QxW|^V-OV%F2D?Q*#?=<iIM(EQV=Au}K;71dY|XvRitq=?0rGk_cK5zEyh8@L|NVxP+KTWK6Bcu0$0mppc$(+O6Q4<EF_<3V2e*FJsDF$AdJyGx!b}O{+>kbZkn~aT!BmfC#I!&ONesx6i!}43r)00$hX-X)_)SXRk7Qv!L8yYf+tqE9TniGjZx@%b$rq#Fs<k$BIlj$~S{@sYy~f17RXJ7)-{4SrxmOjl|gVqK&E*<zuSP4c4QJXoLx#JNrV+o01HUn72CrPFaurAV;=&^c|YOX_yQY*U%#$gL;ZQ1KUJQUAf^+c`OI8<9<@`D{Jr8X2=6nNfWLq=SsGQqL?Om%!~8Wv|g<&Z`i~O2WH;2e0VtN(6!7N6c!ydS$j;Bv5JY%)j7FvBiE<s{veJS-wn^&qxR?rg#YW5(Dc%C|0{xJC`S?8<PXTuuB?$oBesuETZiKxp8w;2|4%*Gj?f%F>wzjn6%O6E=@JU;=quUdyWk4K47=Pztt9hjrZKQQ$lkFOtSX?AjM+H50O6FU9>^(UH@bzyqsVLzai0mx1&WRym#nl3<QUB}j27~3{4=nH0gY+^7N<;84udRWyo34lFa_#v731ZP;?-ytWsWVk-T7-EgWGi|C`7oHbtWilsLVF?ObJQ;%J{u&)ERh+6C;D|2<Ou^*nbyA<jUyWRR-(sYRHqodv>~S+ws02@i#jLlFYAJ@2?6_D>1rCkjVyR6YiiOe`McQdG`)`4Rxt}qH?kqoA>b}dn^uu2nzB*WQiSfG8M90nvhX}ohK3ZOkQ10IT2Y`OU|U$Qjb6M2!=~=zPVzRH%ud>EJ`W7)ZBN)1$Es-s;;XQ4QVcH#SxisO?8(g$Dd$rd1S?EvMj9WbpP>&xt>-=^ydBS-f=0=ZP5?A;&dAoWnSIT+1f5w<xYyce=^8BO;6)igSC9y<)4NV`AL&Ed8{x${<On>W!}~<Fe4piLWe*pzbP7~#Q!DB^=k&*`1ak^Q(Z{Is@uN52Mots{!SsB#Fdk}4xGxrGIQ~d|MtH`<42kTL2|@yq<F5V{<Vof^y-itf<}6YsSD@{EW9XS&#WkE4V0dttFdNP=M){u8ySl5p4rc0zC&}C>N32{bRg2dCzkLT_)YQ%DaNmb4ntYcI|@qTs=#p2(H&82mGTGb9O<0nkTj|StlF*AE$FziFohBXGLe)AQljp#d3M|{E-jI1mxg2_<rZK$i5w?1cK&qpfIzUM|B+<LXCxP#eHWf2(M<AoLG^tlKP*W;a^0F3>SQ)ZHgh$1{r^k6HLjHMnCuRte0exBGG!jIsW9`fwxbYLiMinC9Yz69%}f~wUM%iB<*})><0`c`04kw+ur%n8>D}R~U-|}xBDvxoiT->FlZNzyN^lCMhZq1L&DGxHxjG2RHz}#K^^Ze%N^tcrH}CZrh)z^CiONTnsFG@lzS0^MnoKC!|5EKTC<(djEV-+Ox&3T7V8n-z*&w40AYau~KZ;kC!Xcz=Ua>|Yg}Mf{0xdJe!H;?^`q2`PWL5f!BYnt1joFc80X1a|2IoF~GUgSTF+~Ab$~4}cV!@3I4%?Mt)N1bK-<?t36AmILcpw{*6*XSJ=c$}G+utJy12~1ZSI2ncs;0U4a7TLNr||ltn{bcbx-xGa@O!okn^nY2*CEpd#i+tpV4T}VRQp_dR{g64#DE569#u&K^cS9>{Bsq!8FbNENdjFKuaV7`W`zawhmQVmhz}5^z`LyKD?LT63Ab_-;(SKu_p2tZ?}I%f@@U|v6gA)E-J+10TK+Kjmfs)9Jk*JRN*P3;e(Iz@5vov64^@(p%%ah_V$mw`E}HXdspK0zXI6DhtNQuk<p4jw{`uXTSF}8Lv9d<(XRzl&)4_|@YGzZsE=IiN`H%}|P3>}~B3a|@`Ms5dSQc2gZds{$(^_iY$Jnf|q1GLe`IOftE_)w;d-3tN4;bQdaPiBB%ga~Rtu=n9Z=&!9G6S1EEo119K+%Gden=QsE8Yv&gxDi8yK2+1AZB9G#ir2Zpi+g;l!27dl``r{!AHf_OA|(pH`=rFMkl3WBrk2#xO&GbgioIoMYR!Y*Cr3$44LS<)S{aWU=+iV`VlMz<vSa*o&$K68TIa=!~D3Brpcb#fntjbX$<l@V&qP-)WoKL(h~>!dHWZHr<Tm1Qkg)ygogJ$L7SyKD0jVnysUqcRUZUdmvT$8*+ZHs5M1czOj)2bD`GZ-%7fL=61Auv64gSQJbX`Ff}c_!bvpgB>T|L~q@7#Bd)w@^W@=TM4zn{IJ0}H>pF)bb0bIMg6_Krl`4>nNgu7ydC&l3v5PDFUJ(Vneh5Y2zjW9W0QGDAN-s{0W8llI_FPSh8k!Frha?!Sh^2xWaQ{*jIi(xp7$*dQTL;x^(7vT6EB`{UyWq=6buOr82JG(%tFu9^MNz`wFD@AodA}7WYmu?u((~!$niR|zW{h7J5!JT+?LNRK>szA_tM36l7-XHVdXDzlyPjwU}1Ele7EROzD%eUhHj7A`F%PwCt_n~$xWs8aFke%&a7uGjj(!nq3+?SXjIpr~qy%W9K9jkyGo7@fgkl}S|a@Oiwb|#rt%0Ay)-pZ5`Jzy<s*)__TL<qDG2&&K9?d9DM&uJ^~F<Di&oKql|cST!%k5$=k(*fLLk?I+_CmWMTb=`t|Fl9D~QvNBw#w9V7?W28SC`*cQt=&=yr*6FDwHpee0qJq!lDomDB0><?=FcXt3QFUmce-46UHUuk&(09?sOo)|1N*fd#Q5lJmuUgS+WvVfYmZ1{VS${^WHEw9I;qI{wMW!k(e<sqt8N-!@#<F`kR<cv?o_TMW{Kd3NR3q}qcVzPDCez`?7la&!#H`3Q3}c$>tF-p(LjGc-uA-L3G`Rx*;mIBDM`kmCamb>o8%IiJ(lY<z~u=ZlcqSA3A<Ajf$^<EEp^yq#}0dhZgZb_$Fsa*6Pz3vAVN)tRo*Z;j{0Ig-#~Q+DGUlnh+i>fz!+}GmQa!-t7tbQ7BrVixis!`-<ZfwX-uRO#@Hy%;#L|OX&R%jYr-By#o>}=8RMvZSz@!C-gN@s`Vo{)>-vyXSA{Is&bp8pwhMiHlt{@+eru*v?ivSh5O(sP0_bIbIBS(g*P#vp1bZ|+AgT_|62V_l>c33ne?8^mJ^WoPP=?nkig(j|n~A_F%m1X*1h_e1`=a>`Y6QR#!lqJkwN!-_6$bW(Y$}1kOpc|bdX3lGxe5lfJJyj5wX-(YMbl3nA3jE{>;N+PPNVc2rLkb9{zcv>R_V?b1m9|Y@jO32N&NL|JU^i6R|f;ORO}yJaS9L4mPFne7f4wSb1SyoZg(uMY+(e_B`Zsz-3tFMSk~Uh@b$B#3K#vdbO}6JF!JWsJ{;VqbAQ+YNSQ;~eGr|~tZJj+KvX<7d+;%EP%Iw*qZtzA#K%eb35GJiWiV1*4$4MB^ghv9Y9L;KQU}CrL*|8CkKma&{80Weyc1ZZz8$+O(2!%pdTS}s>PDZhxjv-ehW<A~4ib}F0HE`nVXZn_hVX5reApg2Cd4}JM%mU1d9uP9Ghe$6PS?d)=#~A7U%e{@B}~35cvfwUGjwie_70$xC>wM&L6W7x264WtHIbxkU4?DA3_wcrOUUml3Kza6=Wx@j$2p}XVFPLyL&Zf3^f*#V@+HR{Kn;fU6;oE0bJ&8itzM`moPE+;-!7o~yrHc8Do-YOl~_s}bMtG;{6O*(snO`)h9<n=@x)#w!AqVb%ivHhj=qv%DC8c$qE<1bj?hd5^uY=FwK-PR67p|3t6F6v7ZSh7o`I#761>$ku6b-E_KRGoj2a~sYj?U`S#6Y4l^&2Y@(!*es8>*aP^C^z%gm^nwo*)y%kt40dc-nwBcFWk)ic>r^*G3?1PXIlS~N&?lB}bp+&?uahXzL7qA@Bg3#nnDNS3dVIV`=k42ewnW{a3y@HfHw>Wh$bTM3d=!<&TY5cyfx#XFu!jh^ZPN)^g%yds5HCV#qW3S|}nY$mO_{8-Uvv92Ml^rbEU6(5&-Oji`U2;xhTeJWNEALn4b;lMzNiwy9qcc*ltq%4rgTbvr1D5%L>qu7=dfO(UYLpE6vsH+Ec_(dwG*&_cob1_9PPviW{a*{=F1GCUdaRboq03+$hh^#NYyx0uq+j_9WrGD@78TQra$pCysXeZL|j_;kntH^|<U}2f?IQ1K*D{~Otif3VlEOE8)!B$D-T%L)b%;(l3DecsP0sV*Du52VNAxPK2KY^@ml5U+(pSRllUaNNOwHIX>%qY#gT>fX-G>S~dHJ&G805EWQX$IUqNOQ}{Ya!%>ddtyf*pa2M%+*4rDk6Hc;XDxPqBR(jlot_{CFk@P+s3@x#Rf*;M9GSX@w-D>X#^(=kyVsVPKg_VC6d5ol^1%<nMGTN$57x{afX7?75Gcqp2twHf~r^<7$#an08C&@pY?E*8$KMHvTOG)O;VUE??|~{y}~qO$+yiWR+%Eq$wB)8Lp4;I|CICEM{QP?-B#XBlOa_fBBgl8Nn?xq-z2l`SEUonX_?@JI1k5*T|8!kQlYJl)`xvDirLQhlzai2LAuF^^QX&<s3+iSy3$0j;`wre5K}HNF46GU;T1aHj3Xz<I>Y$x9P1{yj17BT_Ym}R970S5QnhxSsgqr|MP658w)!Tgm*bw8SW#QaX0~_RGEWeP`Pym<1H&^#sr2cn6`51)7k$V=N(J|oR+3Sqiw;97Tyu(v)U!V=Xjpr+B}UhELRqILxw=lyz!?vN)BznRfT}l$ck6O7=Nq=0C6sO{cww<x?a%scne`LM%<_J+0(QzKs4sWNW)=|lA9551&oP2enw`l*h4rY+4LxhC&``XGX~vdh(_);3l@illHBymciAz*_TooaoT6INS<`M37ubN!sNJQ=Ng*N{`P>wr`a!j(uj(dU%n-nT?LU{i02tyrF{2O@&Fpvh?1$_@vb6R1cIXo`G<o^#)MvNN')
_load_module('montecarlo',
    'c-rk<ZFAd3lK#$LfkUb;fDJK{v&o&A<yK@_-qV$3yCmghi^rlN5)=`E02cuD5}*G2J>5Msm;pe^Ip@BeDwarKrl+T;-=}Bd`~HWrxQs8;EUoHv?k$Tlna5Q<@=lAqPQ0VI%nGl#NlLF?CEg;blX9Kr(s;g#(|kA>Ty)+f`Bj=H-sLvU7L~V&^F>^F%Q9Xkm3NzDnRj{5e<Sa9mCjdQinr9E$mhx6a$9@L7y}lCS7pU5A?2;M`Jzk!tXO(w5(C}1PK&%6dKWA7UKfjPmUtUrU#vIV8siYYx2qyc1{+K<OV(bR*M*mF*PDAUF3b47@_?9^+{D>7rXB?_uwZ+)X}yw`-a4*VRpeEL7Z1v9PFTd=GP%`wc_12%8DHaf1tfByTA~vZF3vHMw<@-!q85XrSrd{K$Rf1#K&6jDyW!^kqxanV2)Ofj!Cyy%frp<<j6|Rld>(th9KU@#J39Q}J@eMvtj3?<z}v%e%rig<y=Qn(d*689e*ay_-IJRnuT}ps(B3pXle<l@r+P{kJX{c+suT;u$Z~gqbar|%dw=Zl&zQem9G?9hU2e(}-HU`<9sd37`1rMM1r7<MU&J_sp7T>}*J}`y`HkoKTn4Nd)ZX8y0r&#+%hP3%Eg}!dZoIfQPiRK*Jgx6NFSvMrarkz2a&p9o9bbekC`TX8BN<mi!4nGr|5#9t-@P^<?z~MFgOHj4kNpIPzkGNF?)xp76JLdc!FjyifXY|I0vpT~Q^bgomlrj2;Z+8q%)CVz-;Rg^rHG4nmDFGx{3~vAgXn;`ST7qbWeV6y8L5s-G|Ff`?S58UB?xFf5dP3@tNAKn$*MphELlP*<t&j&48bL~9}axqA1upa?agM(ZM`j%+00AVo1&}%7;_R)9Y~u+T*vb)u1H=~Bl9SN8c4FmV4z+oVXeG;qaP_{g8w!P1#t**Tc%eU+8d?Aj`*o+qBN3fGUHj!k{ld#mE;Mr;!G2227R$ip*N&wTIgOUIW!BVae91lc5-wMcAogc9m3Ln<f-rHKfOBt>Fmwn(eX_9zj@WLqaO_{Ch;9UqxQr#vy*rKd3<zn^8TGa9SmNdoMYryKhbv@KJee9cgcbp|3vIxu6dj?jq|H*7MJwx!|~Y#{e6eGaYmos7FW4^0VjUt{RcGcZMsOZduF|#&(4_dh&8KKj1?ypOA4w;=d8J)=t<$0iD<U8_Ohb5u10{B=8I$lsuBwk5UkU@EUF5+<a_2|JOG!)S5WoP@~{G=Q|4%1g59%p4PbZz*y{-3pl%@@d(8Tk7MW^Q5Zr8CRA7+8OO{K>6>w)*%s&wB8t~ANc$#MiXl%e>pUM;#1`Nr@CrfzN+-;8<%H-!z`zfh%AeLUO2&=N#Uaf|JbCjfvh#HYFG%_~dmNyWV8Z&^jP!EvxAo_lPUs;HlK(V<aJgf9~h!6PW<n77DKW49fdJVpqz52(+F)i<l@AhZ=`}}V(z`D$^mNQcLc;{o-84<=eZ_bX-kI#O7e{!Z@mr0eBH$_@DZH^AlkM(OpNZy>jf6W61_8^hh0o*(yIN`u_p1nPMb^Mk<d}5xq;fy^0q{SAj^BDQaX>JBWpZ9svv~6bMb|5tDwxpMg-4`08$HRd5eDBZrF>E*({AjdR07db8l8-OSZ4wUnk@p&mHey_%91n?ol4NgFzy<NPu%%@Ub6?+&Jo0b8A@_wW?h33%N;Y2btZil;it!gI_G+|&hW<$XK9Vk^Nv{+3Gr(2Qk@5)8_XsF#Z4Q|O^F9A&&->P^7D7j~0TaWanUe!F^o(i{j|`%|AR!d!i<G3j85JXaB;X&x#>ztHNh}NS@+Dj+%z;E3GB(tdkXc+qPmD;mh!sVJ@pGU%@|IZvJjdR_aGxL2Xx*nYu=|uBFOns5LQo~y5~R$pMz9@2On*_VhkqAUU%)n!<c-K9^#0qcx0?)}2&_7q!n%;hH!`|8D<a?!VMGkX12XU-kPRdI0U_!>AtXZsC|!E|lxFXZ&CEUWZd32CV~jMiEdm$;wlpWCmfI`~2xUSg9GF(?Litqd_%0wMvmzu+ttOpOwWa7C3j`Z(r9qJKq=i(E%)&A^J3-c_P0*0@Nyu!vT$o>ZuaY|6qc>onbx|}Pb~8pKE;Y-X$1+z99VjFqARMT^2Z}kb;%u{ug`?nn{sq6`K!eQGFocLwSEs`z@M*Va!0Z0@iYkbzo-=8vf54+g3`<c3V4SWU;wXFWlBZgb7FYA4;lEen(q$=fc>_W~1fIDEYC%SiJX!ol7N_wdToi;Q6+0dzdoM#5!}Mw$s}{f_E3TM#i5t-K8PRcn{~%<YNWZ@w?)QP|nMbA(GH^*2c)ZT63@li8L>WIL0!)s}vM7V4zs;|6a(!*>JMuo6**}omWNCk;@K2A<H_6<n{9|&aVd>!~kUrePeu04GRV%N-3A^j~a%i+;&X&0n?ZjRHKdzEwp`Xc<G9kBgb`Pa%8t=dOH-Um6Y=k+?>j|b2u|1lS0wbFkKuyMQ{>kNqHoPBGyHHD*V{kRBnW$mW*&TarS~2($kA`;iCkPwa1r-*s&9FIEOv6s51mC2&85F$$6*fB{?fm)5j%l=$p$r4ZM}HKcB1ap{EWWIY3~7ducUcq};Jt~nD&h9z1>gaDn;a}rej)Kr&Q%750WdHVaQwlUc4nyoG1Q_pN#fbD2^3(p#{0v6|2|^7sy>pP;*TO^I_R5Kt8`gE4Q<~5+c&WG6)5tAJCRjo$VSBale{zWQh-O+E1jqG#)xM(Wu=ou%ZwtN9E{58B1sfQoXV;>KP3!Nl-HQTbtAP4@}NctN{6rUsZQ4kdA)c1jwE!pj;rgD<zYy-uOuuoTn`YW6G&*MCfy?pVs$ky3|sfTEZ24C#VW35^s@6Jt!7Z4^{VrNWzpyZ`?bxH6#3l=$v&FK)kmeL^mlu5YWh}wC%NH>rh@^VS9M(0{bOqkkf=ghZV4spap1lx%Jg?=TkfjiAP9kux+6{656gxV85rm$daFPfvqzE4LPMk{Gk(&Cci+O{@vddVtM;NPGR0R{Wpc%d6!D7Ve3nx_waqW{P1XP6mlvmx5m3!OIE}ntM0QVK9DPoQqsTiA4Nk2I?-=0%wm8j~L{p>@5Pl#%M3Hu`=t`6L3`j==$qY@b-A8W%*7uHI{s_5;Kr7uz;X^*7lqWmz920=28xKc&Z%Hm5K1)6M1Jsk#-E1hcAmv=qNac)>r(7ZuaWhj4-BC;o4O$UOgg(wVY75YH$V@z=hYV^+d@SFVW%AFl|Jo0g@4)%mF=MEa6VAdzL24)>H>}8cVB=H;6Q2{w?+#Bni}m{O;@F>tjaEWuYMv~D<i>70rD)-w+aw58<C!P|Bmxl1r5upMwL><EglN0wOk2Pp!v}@29)M7mHv>oW;T2Zx_XLTgK(!7#8u0N(5UQOGv_|Y{5P6IGev^#JScQ(3e6q1MHl?e^SbzzU?)c~9cNepxw}<EF{*)c*SIA-bBBDesG$&%2uEP{oiX+r22pdMEU{n!%f@VXrBvaEwPi&G-wWT#diz2POnqgrA0|c81q1#ZAxYhXe@zL9pcgL-^pmeL9-WX6c$%;9}D4<1)=iU}`R&V}vI$S^~^Ee3k!)$@sr<|b(tS(MKFoe1mYB)_M7Szy?_%>2LSxRx(oG83@iK|w5qA7ekr6~o{OGRJx$`7@6X8%LP>I*y>+XzO+>P5<KMcUd>-gz2X|14t@S=J>|=EP|~XsE!WTp>xhVd=aX^5@HYhk^}J@*>xA!VM?#yT#G}VmNw8W?wG~t)t41X?Uy}Xk^iHB>j4bFl=QKAQNMQz%a$4fytaEWTD4aUf;lqNdMR>(+wmQxrgzF5|n{ia6FrKTJn16ro`M6r700_yILBY3q9NcfPSVsVf;DWzOtMS&0{c@NsaB7T5@x?o1&B6OUcBwKsoz4)eqRj)Y-oUM_|`UvXLDo_L3MPA=aJ<p`>S$NJijM8iO@;bFCPZ_(R=5Hai^@4|h8$wbR!JyxwiE)em>D#kKKDy)O_~K!ImZHcFZNA--)8_P5pBnMq+!UCt%#^_ZI5soE@vVav~M%=IU*N>GMkT3Ffy;YP)31OA|ZG#0$HEO_Z!@Mb7w#@#4E%p+$ljdk2R&=xY)JIG2IJ9u@K@lxCe?OIUY84eP*6@h-)(iAQlE&Z*gHW89c9d0l?I4cCzaXDYzdw-l6;9^JQHb;$n9yJa*=_dod#VwJisH8A<9O_8>!;$uLBkj}@Oue5wlUOxqDA)L&k@%MVh$*>HzOC{|8!+5+tooZ!c8mp%D;`oD%^|(gioi-uh0Qi6&vC3~s(p~L{t!9d#@PN6b)1Z`{ty{IXRJR&#(<CY2N#EiL&omc$daLP^Relz%mq)Lr*6!3!`e=3*6mJnWz?lTZx*;cOo;0AVh3PnpC$-(I?-dtEp<8(?d{h19@_qc^HLX-I1p$Z>_+%*H889;?qj;K`PB4){EW2>jg1@;o^44OYl(11Q&HZyEhVN0J>(ubWMezQZXHKsOxlqx4aj7X22%cFg$+0=Qz}UVr4<yA>YGsZPj-IfiGfc$DR&GUYR3UhYUnN`QOV+Y68IjO3E%W=RE5$JI=K|Tp+c&tlP)sKL-M|%Np_v&b8KwqvU^`*7he@&0Vh*7gU={_QM-)4a74!CPdOFa@bFZ8LLLRQJEg}rNUQCsU2(L+{-tab-eX=VfR|JsqBj}sZFyQ$_%1p#-YO}Rawk<5mL;eb;GN7hLxQIQw`GHp1hb#WOV9fWjO72uk{VT8EQMoG+y(3R5aC~Arq~2A#XFX1J?ybe>mhlmux>u+3JdMpDGb9g5^+bnrMsQNJ5@{n6M8(%KDBy$eX7>)>uLDlH=+q{?2H#FSpHA%P7gnPkeU?p*^#4S35%&|fsahzoF5F_>{H`tfVP439jcr{s5~^=09uU&db{zO0^3iy<$2_;=V69cj>r6|4vm?67-%bPhwmJDG*BZe4-uL~Sf@h+RXQ{P!thb1!RV89Ix%E!#8!DJ2iBGyMxM;miCG9VcKX`wl~#G&2hqx<?K6C~t6-GM>o`Sei>W1}q_|NgEC_f2e*VGA^Fc6Hs_2dCG)tJPp_XCzUldsGs>QMq3{mg3xer3!Z{nkXMx~>)P|aYvQNI(kUaKS(mHEJ7$IIa+y(#J$_TP96tirfyj?u8mv(Brrgn24$fUgKz_Nd-#@YpsDQnpKItg*j@3sJlI3ikTTM3j*pMe=oFQ^~Ml2il@L@9%7D%e|Jk*<wTmB%&4|eQ2kHY%aF@wX<9%JO>ooNq6L_jgQiVx*-u)^x>#O9f{+)1t~D<G9A{%jLZB2+q>y>r4cZp3T476#UCiX7{>X15RQ7+07Q~B6gn~U1>8H2bMC6CLp55rVJ`%bt0!@$gbd)>?;N;py7D_HgG+1E=ma~dZTs%r%<{vnA)faAZ5KoHyX-)n^A~nH%s1Edfa^}w4&XPyEY_v*LQ4O?s^{#8kS}}%d62BlpRz}%YprP$LvW`ZQr_+kIBh=C(Fb<yX*XT%s_!o3;W?7GGwMkuGsvNp>V=Pd<GfSeyAnB2dB&yCV;+5|ccF(|QB+ct=46ibW-ynYsXjVyv7-xA4i7OCTg+YTZD6aPU<h?S#18o;ne0znAjF4w8U&0%3q+BaQYKwN!C(p-?}HHSx%L7(#N_rW!^WG!B3UKE9qH+A89TF2Zo-homx#}Pve7~Np{Z41A_-Is)k@LRdsK8>(H>h<(!dj#va2Rws78g5(d7yhj5?KqMvPS=SJ!IkPVA+&NzkYVjpk%TqcRNVouD}Jsf0FQSfTH>bR9EY!l_rW4{!2QpVrB;&{k5$)rt$*z}JHe;mNZa58Fzd8>%R$t5~s1SEu<lX*sCXHTj1|*6b`0wwyY4qNusgF74er2>NMab$dvm@tBdf7LRz72ST;KaWCy3vz*k5)`<c2Hd8CR<fZ*Yq<i3%H8MoCmjU;0rzJbCc$fcLh_|?IC%P^Jeh#|QL#4f_Xcoa1>gCv1V+V^r&AB|_cEzR2D5ERNJYE!7n6gYV-l2@IuvH73X+skSVoaUPo}6P)uuM%V;wfDX!-rlNG%Am_aRwK1U8opOf<y`J=paap3L#xk%ueU~4RJepkf`}i=P5$kdw&FN*7#vQg|2-k9DG$Q8fYaiOBROhzDj|c_O_Dm>GQ@^em^p%vq+?I3r@M`B)SvZBt(vOpN2gHp1UV9XurUWBg$9xA)(=YYI>+L6jY(ZpdM^054Rig8iR&)+>9WpTtm09{t!9#Z)|_*`o;Dn$Gc}dw!d_t6v-HiEf#3Zzat|SWBno0(;BP4CZmF#j?eKm<kXFn#3}DW3{F!!Fm>FG$lZ3g-41PorGcbF#LC68?IkbV)LzFMA&e%zexNps>6DdzrRT0*v3-{}MdD9g>)0t_>)q@XB-u3(K=%6j@C&%uYk&CirB#{P<O!eXK5^Wy9%!!G+<}+?ab7<2z7Si3*y9k}6L>TbbVe7!qT_dVN}<I`%7`GJIx9Y>VT|ISWbs5pd%J@-a=*ltm%aS-CNZ{OXWuom(aW}x2N7dZ>H(EY@43|l)P5RHM&fKv<>caoK1UuLE<TT_%L<#F03oE!3RKp>u&{JmWV*lw6&Dy1^OWNh*A@p>piu)GGSxO{$dEV%l#e<#pr2p`Q==1k@m*St4??RJxmHy0o{yX9HSd`lS}g?UL6dVJMrhiQYl4V*4Hw929yQSaFG?8rbfCMl?}l3zN8B3zQ7<P+vpvdNC3XXTFrld_sbnJnakM%~B|tNx*-xQ<+5y!sn~f72gyp+w7f%%Y9-Omg!Kh-NtEy_QVOJYFRQnn#_Y)^Gc;lwGJ8-%5{)#PlkV|IzH>+VQf2+LWofW|hfR0*MwOtZ0uy*n8E64IM_RqZo*Y;rOreKn}&Za-fmMd7d^bJ7y>~Nztsg;sgb%wZ^w-GY~mITX4)$LRc54&=KWOqDbe3`Gywp6s<_lrfVktG~jE=pG(^mfFT$pa;Bj4C%_z4xQS-Lx@U+-@Te?L3odpucMqW&2f-39XS#-!z?j&a9h3%}$$kK9FKU^I5Y@lm!1#gR%2jriK3AK?g6|=xF#NtQJaUV3YV#7;$i5^|2sugvZ)+-$|iap@VZwcVw-I-8X8t?;hhFSqt@OSL>MXNK@^}4s`H$<j&M;*E$c}Y6!C1fzVed<=NEw@Se(|dpBu9XItUYW1EbshhjR~f0ZRo?p~CUsWax0XZme37Yi?5-;uo_I>r#c8*cZb9(OB;haG{ltv(^b=gYk_UQfENA>Y#V3=k3|8Ngalc-dBh$A#=i(D~cS>?$ChR_0vthWgwKo~yi7LctDOWpyaYq_osAoR9+YK_}B;>L3PB<TZLu7-3J9wQ(v(fuvS~!dkAN_{5`I1r!gu&d@{|t<;9NfJ_?-nAe;sP1c+GKFFo=hwi@c)UovkRccJ+YPAmX#$DXikB+pcO=nuODOVS2rTL+A78;9I%FPj%IH9ku-JpbgWcG`x0W&McVk7kJ3tjY1hgq+A#}^0l>H;d7j{BvOPoR4^Zi_8=mS~UDs+ype+XY$<70nbrY2wCbO>!Rgpn2R%#^>M<ajePA*|47J<#^`(MGm#1bj}@2IIRB!49`tL$I;K;BjD~KAxx6&hvIA<%{>YpWNBg5@MRmWo1|F!&Qcn%gfTKog7-H_4u3z2hWpD0@AMU&F2+7=^dKkQv4zlrXl{}D)PLZ;1x{9x*`&z9t8H*{WIuzR$TX|nCW@6vW$ZD3Pz?j_X;Epdigcc;V^|NhToEg1c?cX~=wlZnBHD4HtvF%Zo}DDDQ=2i^t>lEdF@;Z!Ztph#d7~R=ok-L8>$x4U$<{`DpGFioZ_9+OjmcJ)MYkjXp##>`k19`Ik~MbyLt6v2&bsop7DlAKzV%enqHfxos7kL09a2=%#XaxKYO~u&Wzhz^DLHD_X~-%XIE0pEIoSc~;%HXC)zA1$(nZ&IvdtSig+PH!A+(!dZxhp~1Ed{%zUCpa9RC9<k$7%G5!qR91LYNRU`j5@oFbX@r(>s%1Lmu~a1YccASC_$k*QDgnE-gef87Au=lyK*J6I6-n=Cc@5o_TUbC}yplYOQ^oAn`zXqqdprEgdRfW^*?Z`DNjMkvkOo{}~O=IB~--0bh#O%efsvk)j!x%FOpH`hEc-qMGIedx{)-|_F4`*HyW(k$@pwwKkm#Atl4)q*Y>x&y5UG<8bNB@yCh8LvrBtW26iDg9DNd#Rc^*49S8mC~RCEK1BjximRVs1%Jz*CG}$^Vuh9u8#<A;Dp&evo!p!x8Zl4hNlo^w7gL=-3Ifr7tG5pm{dVYyFgCkJ9!5Wvi<J7UhuoBhOS!_OXPfXZvG}j%zx0z&9m?91Tv0f5>5Y<{dlCnO5}+a92KCN;1|@mAlN}&-1)`v2fp5jkqG?edLypj^CgmtT49x%cOd&Hub~vE2jrrT{dU_&Zb~v>P}{Z(%IDp$WFXPCUOOP!*D<w2G1LD8U-fm|Xt{nk{r5H*D0u#_uW%qxT?5ub&Th}CQVvTnE)0WgOTZ|w@bGc`sC8?KIfUIjdr2v&-Rc959-Vn@*x%gRq#QXDV^PHsT{p4^Hb<Tfo)_|Gs%G?9;x#U1BF&=i;luF}sutyIp2*9f@K;^a6Vt_C_c{(R@X*<mjmot(*gq5pspQ?qJ$7vEu$FG)%kSIw_o;iUbV`~BM32RG4y<@{QgRM-B?I3+03uLn8sd@czQNe-m(n3{gI}K9)ov|n%)2sd!^OnFG2z9U?i6S%O~GYmBi)@0pOsJc*Q|gr0;`~IA_0uh(PU`N9HP?APWw%d0_FDK?e{e&rs{7m_ZD?~tXV5E!qAI7??o|l15(XSiw9D2Zw}wh-r|JWTe<E`-RRVqXJ72FshVyqE16+iWH?Y@iD6MNRnsH0U%`<C9qwzg9i4N(bOi!{as@@(M+hl*GEx4k1CSFWkHc!52?va7JF)bD<%0IlPYOhw%J9BDi7!_hiU+WnfM8Q!y#=|yq;uS!b*5YPyHptfE|RNoh_RW4QXofiKN=!9bql0YLVQJLl0j+WnH9)zRi!R9HJXcV;1v0cmnba1jmt%4-7?C+HhjaDLPtQ;b)R&rpxhh=%@JSIC10va$3V9)+u)(&#X=RbuT?IBqFhR#sia4o^PM_We4k1_8g=tqDu!;|&bUg|)sE!CsY_z`8Y8GBSH*D1FG_}a2gTvM_z%jdRrw%P;^?aDu2d*~F}x};t@90}VhxB#vRVG7H&1Y@>V1iUg$0B^NWX4#9eA6QW;BXj!QClvGN`Dk?@c<t=Df^AN~iNF_vO-WnKh;4=o`PE+F3g3``Db2ptBfFGoQv<R6J9R0yF_fdz4Ln_aM{-mR33I|Lgugru#|X-GUGZV6gfmQ&oRx)aL^A*Yy4Y{YF6p7CG7Q-BIc^jH^EQ2GmQ~_Uo@Hv9w{0a9PwfZXZdIyi$toP}=Bg`ECo5y{b`&bd9q23f1x4t>Tg>xx_>~kb?h`rzFJ@G_G?M?53rR?VE>5pfBT6F1JjG!Rf23Qo0de7GF~GhOYaed&!o3p(U$S5~^0H(8v;~Ftfu#?$H|>f==8ra4OPOKdD}lVYOE3t|*61dL(IV4;5Nh_)!AT-3_PVBf+<6xZP|_Lonp-hV1>*El)h(J(<ntguTR3V0%SgpXiIPOy*YJgGQJsDbb~9c+@Qkvzm(*Fja|`tnzynlpS4_gg?@kZ!>In7It^>WODDoQ?=iXD0l8hRP}uXQ`NZ_Q(7tqO<wFBXj0?dIC9T^9I4|Y2&$fK1V1C(CvB)oF_kXtj|XXspcO~<DZ?-I{!k*2V!KISzN?g>6n-l21^8{q(_p^}S)IMQ*dynrx}}49q8raqC|TF~ETE+5RX8TFNSje8iOd)^f`e1Zb;D50xQUhS3E$Q_WTbnbi>=(nRP<yg5sO0pV|_ckXmS&Pk_M*%R5&S>bh6<jsAOokVzK6ZgcWU<647uJNZ;<8FRU#+3Vzd4d6#o_nIk5nE<cXv*X*83oT}2W<p0XGan@bRnMBF4t}R8*E~Tqh71Llhx~gc5t5lcLZq)iz98v4#A+pYKs1n;LKL`bG)p;xma>cpi4s?B)0AjSh7Ar$*NDIhOdCP$4?5@csvmc|=zev{dca{1TGjngJ4<$x!8wx5@QU!V<P4`+})xiPm7^J+%JDJN)hPZruv|b&nQb&h2^+p{cn>gce1}@n<c;Wbn8ZcQxn5Fv=g*u$DljpQ&_@WchIdZEHb-|gVEF0g&O&TRq&J?AuiTeK21!JOFP_H>tJrGf%7@PiT0@1b!!}+yI&?{UYJ7Kj*a6e|Q${!hF(k=7rV4}}q$n3G(^s9<U=S6~JQ_p7731i0@?%u5G>Ysr?!yN(G7^43J!r0no>UtQz_4)alz71_DKKPaV?BA@qFlJKC6NJ&^H?Hbw4D{WM9p5`v#)7M*hVO6{4!@_jPA@K4*O2cFw|$0XSIa!&S+%T!m=eRy&(#c2;mCNxfsm2g)<jv7{*FAeT|I?UM!oI%=HkH)=7LLpiF0H-y0!Z;AC9~kwqRo1y_yqc?>lx|Gifsu$Mo5@FX$RS=b|!43{ahgg}~?5)k5lYW#9EfrWm}z*uE4F*xO$_mjc|$KA9Y;<J0?bevM01T6&95E;Q}#ceR7IDerh=fD{a?AyPRg$#<T0G|j$y=C?V@h2<b|2uiF2D&Hq`dG0hE{0|@`ss{')
_load_module('report',
    'c-qx{-E!N=lIA_10*j8G2HF%%>c_UU%@Zr@$E_V(R#@ukI6*TwAPGunlOPX4{k2ySbGz3w5&H!D412$OzYlSqWWUU;DpUcWD7ia!c6;W?1W=V#m6es1nU$I4`~KPNHd&m_(roD^ck|g|88sSbli6}|?+xQDn=QRXoG+6_nkU{ky}Vu|xtC_%@+!@}B)dr$vuv86@`m>%o+RmL_CxLsuCvi38F>d+i`g{2o;DWA_&P_$<;=^M@q$X{_&G^OiI+~}OMHqKi8orrx0!dFF0Z_4yqr@n(g9jS`|&99F0SIGhi1{KM(o|r7GL7U3{4TN>Gkl+i_yYW;ti4|I*i6<6YnZnBzyc;M(1ToGD5NYdE({i@95-sw(#P{d@=hi87}cGy;{Vm0~l9v=EdG%F}ux^MbnGXn$@+-^afoYr3+N`hO=zBK$Ekvml75);=u%8FK2`=bS;aQDDGJZUrGsdpE|fq?v{j}d%Q^|fJk4tMSN{!*V93=$Z1kAKrb1k)Y*8<BSr0TJVc|u?>ELky4UZIua}stejf<tf%9ad3$rY5G}OCvCZ$L5G9FIioaRV<GOtYGV%&}5XM}kT{Qb*IKddPj0Se7+?oIhuO^NwE{h}iC$x?sEVCVOYv$=jX2O?qyH6KZ*Eg;Ku_yu@SMUStu;qh#N?@OAq5AogU``IvF&K6Q}K40GHvS*-YkT2t<_!^C-lV~`b%nZy=@7^BJvsLDLnNIZQqv>_iJIRJuN#69%mJKNu>CeMBAI6|6^!}jy=?d#1FTI?Cl#*e*n9Qikhl57rJFop}Z?|#&{^ane|7-u`wCTz3pYhx4c<rrdYiq0Ny^eMo$0zSp5&ESIw4+x|ZztN>0j$^?Ur#0*Lh8#!GMQjm;s0d;VwDj^(eeN#dlO(j_hy;Aq$-VzPe<?HpPZ{!^pkFBGuqywrgnE4hi51B=5>oka8X)xUTM)aX=N9yEovNpJiRza{jUuV|M|;wIZ6CIZ?n~u7x7)1<GH=l)CGoL=y^*$Pm;?d8`*C_Majf|aT8Cj31)k<*?4F)PEP+3?fKuek2iO>Ui*!ApH2?>#nH~u>!Y`RqtO^8W3Qht?<YwRdK-W7PG?!N$G||q(PDTOFXCw)UC)W)1L-<9CEPO_%~P}o#59Xfd3=-LbM3b=Xdxo3;R_?AE92~0W#YRej~G2}K^bnP<Rl&>6SpLz(k^&MjntK_G=Bf&k}@9=jmRyjCaTiWWOSMEGDK0DirRtb0+>7NJ8{#f{*w%?{@eW{-?+)kMM@NPvA9mGPxLlg(Nq35NwefO9WAf$y@i!nAq((tGgSZf3f$c<H@&jR19)$v|KTl>s>A$(Njx2lV(+Hu_4mB7|Mh0C8MVd_#H_I(H~!dvdP~Lrf8A)D?*G$Yd8xFHH}|*q{RXXE;cn6S#s0e^H2I&*t`dOZ{hnkU!eiLrSKi4onaWD~lHBiMD_rmcPjc~ii9LT_Jo0|tpAPrD0qyrdKs?D4{)CkpUr(0i3$=w#d^kG&WzPf0TXw0%9=>$BJUs<|a+eJI`So-fFYf)O=O5wuns;vX(hL6a>?HSIfKR2M&yWh8t55&nUB+`iY+CT}qAw+>;JbLP>H)wlNhid2iL+A0^^k`1yw8Gx1}0L%-~Z*`yurP9aCZI#7^~|~<18J|CZjb#a_n=XYk_fsooaD|EfgClIAENusXI=S$*2#`KTZX}F})z+2{Rg#R0Nty8OjCZl}Yg>8P!3$1(#in<H>|-946yr!Q$w6a-U|GgzDj!{0YGH$aT-S&Ik3<t9yyxioiNda`oVx?iqNM-Wj0vP|S=O2o}C7A6+0sF?Rn!BVOsbTEXcy)u{Biwwmb*RjKP@rPeL6_`DD4Kc?^dmkX?ClwVvXOXv~lWVCV3>*7}~SX<fYtdy(vx32zl*dGhQ?*DrB4{yD*c5CBo2mjk`c@~A9EoOswkP^p8hj_s}s|05S88R)4MgzW_ES7|h`=<hh#G1vUnUJsf`IMT_&X%)F5=3}(S#}NLhmf&=uI0HOp90Qehrp5d(gT+0FYu(9qM70q@Opp7jzgQy0+IsQ<|0?381~PAcUEk0lNn^!j#mi4S4nz#wRFFbm>SAHqvbe$SR_!GGM3`<>j9}2*rn1-l2kg<f`%7{4bym*=2t;{*Yxg-eTufhPaue<huzmNNr~}Ylqbu+6c6N|P=C26IgGzg<KJeB{@Co~w7r{R`5YW9??S|y@#0ueujt1l887`_k0IQod5Sp+ggfb~B;WMsETab0SjVSnog~@i@~YD^17md!1*)CDD|K-qs#PEwUi1ON-IY?ef|NIhc+%Mn!&UW*Au0%m_*+OY{`Z5=+4q0-6#!Bk7-g(f-$h^(eU|4${tVQ_8o7ZRS}4UgD8@I4^EB^g@iYneC(j!X7XR+q^x%K`aN(UMOW#Y!9+&kxnBR+!7yIw~_~v_PH{oLak4IWV;Dz58*)AB3_n@`Xz~W;d9&}-~DUCsKKPYX1r23J#2M8l?GJ}9LU`;F@%pi=A$RJ#ccxOb4KjSC8gq7kB6vzuhkVcQAao0cGzc})H{A$ML4SO8a`87i<Ug*gLi=6afZ@Ep9EWjdYHMt>l>@8N=e?B_6IQe)Axt<5I=s?szJ~`cgPjBMM{3`CWqRmZ^-z||I!IU9FA`8kun!5dylY{=z=^^tP$Q#RzWIRrXX_5`^8BO?rcFx}KpI-Fee>^|;dto6-^M64VQt{$q|I@pp3%!YrG%FXVc=ZIB1qgX}{>$6*Up^i09~|}f-+ekdI&`-3QWGEcPuDb22aad02@(HSDDwqK?<V)YR){@(@Jpbn;a{P}>y~@PVw-{MrBKb8ZiOCc?eRnvi>-zhKnRmrkN>?&4G9Q@V)}P>Wcr)3UOUu|;T6P$6{siC6ac~aph2l!J<Z6-faUMk!d-<^yMf{rT4+aaiWY2nr4~LT+=fL<?G)6}dwj8}l30{_TyNYtlO8~)tC?O90A$BeZHIW}mpeqwJgGn2^HN6$C9o|`u$S!l&H9dUtLRv;AkxHIh29jp`(Zi_Kn1*0gJX8Piln8#y=WTW1)=;6y&t`H)Y=gM#U`wt&EBQqlLoFfyE}AHZHygvV-y=ifbFc~U(e^@j>CkuFIrrK*&T$jehdR2a29}So9Mu1h-CpZc0h4s;_I_aV3rq`Hh6Skgj1a+YtNE)?fxXbpIt9q83bR|J|Y6F-bi2wpXW+<9i_u1rtwG2WV{?+^+_ofG3USVh7Bf4|CIYe|K;;Zx&+Kc4$)|NJ)b09uBou!D?#vnpUtMOeq9F@C?kyZXXE;gtQ5xTfUS_|irw;<1^f-hk7uNBG71l`Nb;xsF`fe_W(yTmHofnKLi1I7CO6%21ip@v`_vYdCw&MtC|?ZO1FMwj>9%@ZWme=R#V=(Ifo287B)Lf@O^@uHfYORU_uYc!=F2{DSea~tn;Vpr#ewgph0uKGrtslQN|rQU!%Nb6{XKWJDt^vg(2c`BbYn_USL^Daa1L`%G719Ke}VDBy9q<Lyu9yNKxwEE=7W}4p!=ZfT>-gCPV-F5ySwPNdyEL)XsBinjo>|g5q8`3sEM9&tRDo;-JXIw!BLBVO)~|SuvCX6sks1nX}O7F)cWt~JfL=)G995pI3{AY5bQM+@_CV%@#+FJAVzUEkN6#po_n={%3C|&WPu+3hUzf*+e;X^K`i*n|27P50Bbh>s9XJzItm-y6zUyJ&gCv!BJp6hT;iOeqq?_}WCR=3cWR0Y7c;D6fDY9q`5US~8zq}1A%ei)ct3e9vw`Ssw19P`Pz37QP`zs!a`=(Z+u96mA!86jt3Z*aD&5hQT<JpAFbu7m73N}W${k~>1SM<pEY%@~w}6h>*?RWsTHX=4DMM=;hE^invHv*>zTRL`HS5@m+TTBfEN-WK!e@Aj2-<%5$ZE9Oc)^Vj^mvd5H(|92Q}Z4h%>ea)X>`df81x`WX*ezJhkhSQM_LZ<$)rxm7f>&3!W9yc8G}5JE@F=2j&HWm8$8HV`Bipr_D6Lbpm<x8KimojMs2pa$<)Cx@61gKI)e@?92jbx*LHE1G0tw*Q9RDuT%x^7YrrrcN_(1}JOVGM0qC+yEt_>|TEGz6O;3Kk+Qs<086gsXjJ)Q5x4Rv04c_=l6m1uBmm=Ct#Vx37);@1q%@TkdUeo$5K9`qRi;9>v##O8(RmhG9`xgg4_kTIF6}p|B$_!r-S#|uEFJGdc)&f+A7`p4*RdOTF2}|G$>M@uiX*f)yunKxFz7DU|GOM9B{ji$a+HDJ~qxS1<qOTf~Q@yJWiv`0D31R_$uq~<Mvr9sA9*;=3C4j?XoC$tskcIpLTW@y4+EELK#v-HPn+2v&piB~<v#<DCi-Jm5ZIslaK=<(x1caKfjKpc0fg!4;mj-Xq_L$-k?CMk{AmiF6a&5>iVVMdxgyN|(wlYOq3O0HIg|g!wv_0~lIUQR?mpJ0pBWb%h|0DfdDGpcuvp1eW(tfiu@-2N5i+E$hUJA8T!DudoADbTZviO`~UFi8?(qJoOwTmlPO#KQmU9J#_VmL~XV{2R<EP%o!D0p%hRthPTU6(m1mGXPhBEcEb5H2M@4HkbPGs$PD?e<%K>AZTW->sa4vQXW#hqzf)LwT_ka>%NkuKlK70ezCjiB%*^{4ZW>uQJtb5*hKQO|wgI#BVAm-;A$ZPY!ZrYT?2WXE_;CI|P6p_HkfbKjqq1Z12bxI$9()G9yc|kFf<`Q^2di>&-VU|9J{5pK)sabx7K)YYAPc6s}hRf1WMU-_dc1O~4L3fJSuONJ<$UgpwfwRvAp1@@K)?F)H7jk;!Jpcl&2;eHhyI{^$Sj*n&2U=kYM*qneUwtYVY{fK3fxlK@yJglp`1sJf-AZc$Y^z;z9cJxwoEeA_1~1|CIRgSshidl5;1Ax<u)a7+1%*G@Ke3$o(j8ud$RsAjjRS+=8kg&noVgeucJqBH$DK;?OQnFSXe>Ops|)uuUhjvJ#h2y}&)0Jv>Lnq!~kx*TTAf`*=>c;BNS)Tp>%EhE*f`7D=jzbA`Xu0Q=phz^%E?;BzRfg_zLAIjteQ=mbkn3<Y|#!jQdI;h$~d9<#UKI-CgFM`2{{n&znG12jibcmNlaO3@@LpF2tpX8j&vZ`|x+_Q2{^*Z#Ytmh~!$<9<5P^&AyM(E<LXR}V(p~2phra9@O`I{R3Qu=aZ>z0a0SrI`M8d%hBgHaNu_bMIIoNm%51Hz5$WYj1rHaFiO*4gT5Nt`iz*=pIw5<Q8SUhpIhCm8AtpK6c=OA(a&O-x%Bl`!JwK-{thZ#>aLX*TXOGUkK~rcBnP;Mk^7Qb>6#cIwS~LAO?WB3B)E*ONW_zWP$_(Ie(av^;Whoek*VYV{_1Cuf_)U(^xk`oll>e3OA-Cnm!Us{oe~{S?D*JLDB3i&Wn10B`NO-S>W_z4s5Cq1vWmGTFdhq$;~+V4L`!xoe7N!^-nR%%ipgV=8(z2a2@^fphV8rHyYWERA;)0As119!BGy!4Pe#teqBzhcGyI@igoe)fLd5VnBIEy{K8DOn!N%tK7m4KED6>>6~pyLm>XUx5xB<I54lmuEHvrY-$*s7W{WN-E$CoG=I_wP5D4XPNB3+|Ma7pf48%Y_A7mu@w!CC&m&yz8fH!`z|5*Lp9pS+BzHs(WI0Q2<obL?rgRbL;FQMBfuV;(Z}D^=UQe$l;!CgngrIYyYw%Gv0-od9!D|6XYtxF@49ReBJ9%K^p}j%7dQ{z~$;=9hP41qqjnXvbb9fSdxfKI}?9}}QIU-;Mw2464wphiO>hj+Rt^*23J$RKG5n?11N5{)#Y$B|Rkb&@wVc>klf><nQt-&};hZNA5NL|h1pru6`?eOn1gTO!imCvU?{rZuQ*iR1lDTP9ev-Qw03b4mu6dnE35oE-J_xtDPN>HVdOW%lg`y#BV(Lhc#vkw~qQCjl1j(@1AA2Z9{8Fd}NwEBj<h#fx%_h=OEq@OOL(K5<t`<P(XAgtM=7ctnKCuoc?(j|8Rbx@Rd5lG>B5K+r4ITuV(uw#U8Dq(NfZHqk$#2=}MVS=juDq^YSgbrKP9kBS=DqwZOoy8q@G+$`jo=5&cc^!SuiiPCv+wB^T!rNqJ$CLBWqTW*+nq<jCZZ0MkWQ{h`*(mTofOO@}GMz%5i>GrnwL@6iSc@AO+UPPY^4cxP2cj1H&qJ)g&Un%SXYw1)$%vyYNDG$hkv%hewgFmgq*Q#bWZ>Ooi>iE!m;{@uB<8zvjv<q_xmiEgO8PGmO>>2K59^}42-GMc!I}<~)f5`#9eTLbr(bTz1w!bIeOVnbOS1xojM*f}V*7(@Q?Lwc#rir+gr=fRhiuhe@lwdfFM17OhxnIa^Nx7^t<v6;cU`knZ$5p){8RiPM+pwV*;7`zwk<9P*lq6mg-e?bUJ{JZQlszD1m7{i{&&99H(i>%_kyeL-X`da#RGZX+}n0vZ12gl@vWO@m*hCfO{cTy?L824@=+QeT#wOw@wV8ZBNYS_pa_ux@rjNPSXyXFIlQXlFSV>~48DryLlcEFgdbSKeb9|!ev>aj%NZzM8+Sk$K)wX?1w<7)A}n+~0r5HFK&6~5#{4rdFV#Hf-B&$>35p90RBRKuh+=v3*(LEGo*rS;;xt<Fmf&-QWTa?J3H2uUjMT~qLdm>{*!yt)v48&a{@Ib(H?HO+R8ZThoOGIg2Bv8A>Ekb_hewC~PjIW+KYjQ9h!(VJTEtwdtS<8e2}ok$g1b<M#X-3=KW~elSK1tNHD>_@h9Y!1D7^$VBz>Oi2-HnF4G}qgGR9QKqv;pbq&HEe61@$p<(TcF%o)t=(QCD1x@WJZEO%*uedLl6Wpx(V9nEgRD`DM9mrgKBfmRn{Jo@cAUy`pL9h`_u!5f?EP)L&#bJZGhqW4Wt+W|b%_4R%%hN6y%XtSpdlGA0@5o!}-?_<Qq;i)=m@~prA{^Z@M+B)y*D2>YFQ}A3$SQ3LkMQ*Uq;)Qx2A><bk6^nSTgLy2k2$~t!-hwq15De`8bkG^_QG&HA5EK9<UuZbP&#xH&e3s0|;Y|GaE{8*^j3rdg1tT49+1?Hrt?rhHX{MJ`(Y?R=Lqu?C97YF_RE|E;o@BrMbn@=!i-#`P>p7M=F*`;J2s3Ugi^#+Z3MJF8u&xME2xA$WM$Km-2IABFqpnD0T?wJpwnpkMxf&k;7@V+thX>E@K;07mb%>qJsDu>mDtjA8PsA|1-XO|=VjS7`l(vW&1wWG=d`@8vIzk$8Nbo;GNP>_gX@oi)3}MmGub2IPfC%fc24R~`cv<3G1ins4v^E24?sW;p`8D%Ulw1VquB;*2V7bcA)hcR`9o1F$BN?z;#o%N^l94f@)D{Cpw|Jz9@a@6U1j_cO`xus6fxOr@@6@KoR?(J@LKb})DhdR>!n#-~&fnb{tsS!bZ0@{1JZf1-c#79iiR~Tw+upWo;vkMqENs2t!8N_jZ3#9Zc*p#o@A~g(G&nR`X=vwFeM4J21tyymFRVNv(b~c8;j5$l)xEbOwb|<n=e@fOvT08;zcesky|oV89GFh$+N&Di6GUkOd{8Db<R<ED7^XdDLq(%{4=RXk4r2xzc9_iarWjWsRTn39ZI<^*urA&)A{vi+d6wiKSa<vN-)x6A7AK9w*>C{ki~I|w=^zbsSg>(sbh*8A=^?Tpsun1Xrr4`6+)%4(dMBd?>(Cz7YnA|z8Gr?8Rg6c)&Z5qo0U-Bl8{QzHL$&Bkq`1Xj1Zaur6K~>Oh}wH;m3Mcb0!)YHcI(BD0wk<d&{)*v<#}asb-HDZma#_X=MIuEQUi@$S}OF0&lX#QUcltW3dMl*h5`kUxa;%@m*o-w6s$CZcVv8KLqK4J_Am3aB4n}dNt)_}_zTzoRLmhMu#l`a-|p=1zwy=AzLL0@3#uryS~Z}pSf655^z&%z=*<!R)Uv-sN7uq&y}I>=S?Fu}`({`7N!4(qMNz}wn2KO>w@h)HJBm$6xD?xV0%8=zS?jscqmZ{YUC6|q6xt}#M;Nq?sVBgEy;<okPr-^ls(GYPXA;$e8^uL*c$eZPds;51tP?Q%q&XSiAvognlFSL>QTY?^QF~?5AppAmjqAgq<Ho)_e0|(HJQi_>OiKdMi7or?=;-bCz64%P>CAL<N4bE0cf5UYyn9f5X}8RmH%G7E9-3Sf9C@ix$MSO7-u`2SK@%Q1oE%3#9hz?TTI^H;2H37frD|1Fyzk$tW2oB5fkx>xa*vn;CnKSwYh*-O^o=S^b+BgGE53ha?;KmDAVf%Xr);-uavB^CVCTPkA|wiA9PK89MeHe8XlQ22KV%61j>7q$G7^w@MVN|6+FSO;Ogvi5=GFqt`pR3Mod{5g_*$EITbpfQ99}NTi3A0<11+Dhb+|3rXtaZz=CHNf6PK)2t$4<zM{*Wub|&6J+<odP#}y8LHr071!0)9ct)DTzJJP#|pNx&1>7ii2!<b9TAYW3baKJ@ePlMlRaXXru6e@W=Q$wV7Tu*UK@>?$|3Ej8kX+RBzmaGD^8_l-XkbhjG8;eJu(6%VYKG`Q(u_p4hy7W}#m}ehd(8?nH<7lAfqo}&BI@(yJKu&B`@%_>91sLG}<4WaPjgc{dSn^ApekoDHezkBlCfdX5>yj+xRyD@`qV86yZpHTGepzjRqOHQxHyRdIv)=0vHZuT4!?q;?bgJkZEt12-Z=uNT91W?cR<=$<v_@`VqP4iGyWkZa4{bUoy+L&qiubb5Twd{P+opn5&n^MfYix`Q;sSPrwJ=!9`EvZ~_|5TK70~cK+~D+9C7mp<_kdlg%8o?~GMypi0NN-mes#o2l3q^f;Ba`Ikn;^m)+%UCN7!Iv$Sx5<LuLWu#cl<PVGGMHOA30`M@g+&|L_0uul@=_fyZgZdpIzvu^Sdtn%<kL&#JIdGC>u4Z!HJ67z%Gd^zVP@*b}N^Nu1hDvK>n}66ZH~a&ah#Ml?GY&N#?kiwSD1hDKHpFGVl3g@A?WGVKQCG1Y8Kmf&261r<@@fA{*heb_$a36arsEICTio#N;<t?+8m3zrGl;`J6aC`c36hOlBzoK-{<3sUZyvb`cAqar3)Vj~?sijc8knOoF~QIoNjm1rMCZb&?9XsMOGqZRQ4cBB%m-KVZDMvhQ$_!u=TDwOaj7h?gi>MCeY&-1#-^JnV=w8!Sb<(@}Q8R$~R;&NgCBdlEFl#sKT$QC(eM^Rg%wzImCTO5LDBmC<+#}(;#=(B!s$`q6Af90M$aM`!}=O^c!vPK+{BYrFHN9>7wuz$9HaB^XxN(G`@1uFsV+@m}1!*K!f!!d!fpx`5-<?Z&0bOt850LjplR>0~p_v&34RDMP2L@DW~)jPC#er&olcFWl?rJ&$KXE|dwAu|NWV>LhI483lChSmA8aXvISH$5Fjs*iQp8AjyQjbsE0shsXeu*xklS|x#msX?!)Mgi|Q&A<$RVgAlZ42&Q8EijGO8^ehF(~Woehhy{7@(@t|<1$qFy5-=EIG2QKQiiUjZT}S)a&`olZ*&GFFt!_}fMn02WL`b-0PkA8?}1^_s{*6FqUQIM4^{cNnYuQ(m*u)9v_qn1vp8cX&sNLUoB^*%6?K?AoqzY~xFC?+sW@h{-6JVCD|nDB`?4Jgs^C5xI;N~gl7rb5PLDH>MG;b1k%UuXB1WD$l`#6_a7-@d3O>kke5ppiVAm@10gsxW42$<NDbt~ELd(;<{FPr8$wbHjQI%E)D^;&T`ONEza}hl`gUt)dU?ZpKF{>I*PlP~}$wm3(CoyeY7&c8CIr-BYaRjr6&vPBHkP&D1!58r$lbPZ@j^3=*RIAzf-0XTzb~`s+UTDiN;s+sqXc9|H1K<!F_T$+5e&l^W@V@`+12W_NtH)pA{#5#=3<z{a)#1Y{Y^T4T&}fjm6>%pBtoW)Ld7uYD5G5!0N=V{&G98Ncxe#Z}1$M;$iklEW5g_wModEH#;^2k}(j44~sgR4*9nutbXZxtetwa%NTb!DOGkb`=uyjfz7CXDfCI>CGBev1)(gsFp8K88j{43tE!VG3-yS3u5rVi|zodWJF;@pzhMPZS!X5w|qyAxX-ExM{dv#B<^Wi?7s5*CQDug76X$V~I+tQ<-s#KSA6KTGza*7rQkr=Wx@@8gl@JCM0>M&Inh=P*=rVIfm`(x2_>utoV)+;C=<9$MD2O7A2OI?Nn{+qO)oyT@<04vtnL<rQIHPsFy1lXpqRg6YWnimmuUyXwKcY!t({%vv=~HvgG6Umx%8yxlRXGiQVB5clj#hDXIUCEFu~0P(Lb|Bc9vo4f;s4Rx3uNqG+R>yI;sIdf7j{sO4ROeFk6-rMReWN0M~(srfUw*c>xpXyhMTHGsSiO-qZ>Y7DrVbt#WEMJgYu7ry3={WJKwCn2>uixZ}{!jsEIw_LH=d2vx=5|zza!y}I$z&O?>8lkZx2_YLpED~)&TXFrt8Zz(2(w$)`qt-6<w<oKCi(1J8ZILB9(vBf9W69hF{6YTDhSW*(zeAnqDs#s4o~{Fa*HhY+3BMl$@dU89_<fvkI&hO_<cJaF?qJu5^)(xs^&xWWO>;y79xi&!)U$ibH)MsF|$v5RULFz2RKX5P>Rn`x!%L7wNj0VqqT#97ikaxuH1Y9IDAk%N<5SMORYj5#wl(~(AhOjoWkwZ3<9N=2Aba2%kB>>V*Jo6$rpYN{=iaD9#i9#4(MeDIpjY7p@-NJ{2Pi-{-rVZ7z-Y<DBEI|<FiZO2tAHG#b%$&lHGkJ6V%=#EPaUY$+#w4GNl%-Y{~@+OAgA&ULw{D!!pTE(^hGA%&`=^fH|c$91?YhK&fs`mS;zvB*x8RvWdfyXgh%VfguC?I`GbiL`K`||Nb}6h~&lLFN;#ug%Ffd#1-I0y|mz$Kd59boXCZgDBaV#<>ut5TiKODWfNK9fBm;rQi1LZqqFE^qmE4Nf~))N*?IcNK=*ood&jTsW}zK&NASbO5zYPTRv_55wstq)+COU>G2z~<X*1*v9*N!n-I*zWv%9cjLaYt(kvS2){)L2p!=)LCbC)S+W~NpHZdUDyKTzH)exdfNA9~@VGqb+BI}CR_tL?PAvTlh1md`HncSrIg>=67{jdCgmjx3G`>;_OcQ{Zt}IuPK68&=KV;-Vqm1sGFGNwjWNpg}0|x^mj6Yr_F2s+0C<YL@ctxsstI!h3oQnELO>AI-jI=TP*_Gs$h?b0CW2(QA^%RRH)ll(ok|;7m-#BvK@~cx6~n*eeM@UOkQ+Czpe^!D&D{r2RSFF|Drd7kB3k&ldyPj$S*xvC?2!o0g^Y*KJvqO=*83>d<A8e4lnDKEu_jx3GUQLXHiWT)j^{zAOHJO;p=v7I&i8>u5?`{j92nzWyXi;yx5jt)-+^K}oxhkxyY5s-vKOQ(2XrLxZL=sfCYI+ktJ0kV_eu+*Sxc-iyYg7O!V&^c6bgM3rB0KL(juhblDE3T8t#4|R+racq2ON^zh{NwN*N;X@U=$_!v~N&9t0%2r_Y+O-4AOTlr^GWi;*Pr1=JvFoMoixDp;pK;z>efH%ViYidFR&oIr4=SE?%P;CuJZr=?ivLP@8V6ahZwyiTX84#tamh3H^^Uj>lMh?Xw6ipzheJ1_A@PAkXv$R~(Ct!oZKs4lY~2M~`N}gANTXUs!as-W6O4{<3L|%%pFB$O6O*evenI;nS1?MC`uG3(-^u$7LM~~bRH*D(SJz_|HzIygtC!pArN)N*{?nFP9RZ-eO#p0YX2OU#Gef}h?=vv>eMyobroph;(k1zqO8?KiuK4Q$7+zgxWCw2VxaXld(Gc}BMfhwt-J>INE-ul&DQ7w5FzFU&;)jzkxoUHfQa7nQ@I_EvQHk3@ziOnVwG2vMGg9VK>oyNgZ3!0jHG6pZmHN${2vuUs;svE6vUH18d#cT^DqaTKRf8z1fV{#p!eV+DTMg4I5lxlp6<4V|tZu^G@udzK75{UOetrL;I?RIO&^Xqx9OFmOk=`{{C%)<5O8TT+GpcsMsJ6CNEl_iv&l)kRa@7wLOeF_{|EScV<9Bh2&zH}Ec`4(0(<>)^@E;c<%DE=kX3Pl`NR|lPBb}yaAL5XceLXVV`-#?Ir2g(AYYj1m<eXw1T4G#aNr6qo+i&TnOL8Jb{~@dnXZcdyz!%fajQ490<6J(W4Cg9E%$ji**VwEX`HGvCzGdj+()~1)p_`R@TQK*Zqqb?=e|hZRB48^Jk+CC2(<DYL*mGbNzDFfkkkS>ndV*w@RC_g*bE{K{5320k`gE8d1Ar@`aIB75_<OJV4XJTP<3~<d^nYI{ifNH1xj6A82+hMyomiTt@xFZ5X~V5E>Xr2MRVH5#@j1i<W$!Ec{-qaX*ID{E3hj9C7@pqxA96mMbqEYH5gY27-lO}TZ`~lqXSFJAvN}z9oJ!SAn?+iu=4#{>TF*MAN3^YV#N%90<zDgi=aUZ`#2=*~ld(fGF-hV=<$BkjWs`f$^?n_Z{23gGh{h!my6o3xOW($U7!^)jL1->(kwalg4rN~<_dEtAE&LhmsRZeH%*nW2SS}a;-fU?|`RDiqt6)XkHQYCMso0U*I_n=)xY*N`tfm%g0aEiZOfGxgD0#B;wSxICdn#+BPv<p#!z>^i9@1^kc(Gw$OjvW?NSwy4Nc%6TZ6J5exa!mVN~4SElFzBRK@c1~y9;B4fY(LNS+OjZkpM19u}0n5uG3G_l4G~6+%SrbdQ-2muzsV1aw=NWdJX4mvHnGIHtrz<EJ7?j#TA~R;S@@Z3;;@v;J_$0>wxi<aH7`pP0EC3zOy7pmb-W)2Zs{5jw#ccJ$2N7h6WLYHAaf9m8Mkt{>8nDZQpoKNHKVD)$H9=@V0yVge6%u%+_A__-!ownD0CHKF;}yb5j3Y%Py&S%6=j$2A?(3=}*39%jXOO;MKI{<CgXGMowtfSU8;wj&vFUZ^Yoh&TDpbPBCQNQqTR~I#IoH?Pb}^AerZt$<uBxY6dCo6X&IaW8x5LHOj+TeGiT0JkV7~{5?Jf`WAPU(ED7AdVQ~gWCbTE;_O(yNu;KrGV=*j^jE-VIMpna7ASUylB*WhNFjAMjy{8K-x3+Vum}qet7!T8GDy?9qo^bI6K%AM3ySJ!%rT+j@=sraY2db68@J$QpHS%$I4OY6meBG2I<r*YMWm{!D^*#ZJK8=sVs&5lLpFG~HxdT>C-+CQ;J#^~Y8)=vhUqF*1`af1Tg7=Kkx0{1!Mj%1)xea;i*$>^*iAG;jet@P`_;E-v(#dOc$@Ym$i>?gL|VEW({8{xPs6=si0HGZ+@+?ZZgDp|NR&BW#}!}36v^TJGdJ<iML;ggcy`)L@pn<lx<@*9YoXmWP3m7>^L_32%qhKB-R=i-Jo0qMDnLilIkW6f=^)FgG9en-P$grmKyY!n781JD9}PM4EPmxf;hj#$C3$<OqZK4{z3B|D0JSin6dNwOx&n?V&?xdJ1Vsi#rc8=`&f-of51ypaj4v+(M~>|TJR~qo=x{#gN+myV`*Uu6Zqz9rBB3&*MFo=jk{4e>SECB`P`V{SnJ~hy-7fKIlTcNuCdt61O7f~&-j(G|rP6DSeJqO5jz1~EaoR23JX%|O!%>|sPg|++W?64&TFQVe_4iyc%}LhZt->hkfhu!sE_A$9M=UGi=`{~C0!-h!8@t%O;$<mu@MD>+-H25?30O?YE71_&bLfVa>YSSrF-+m7@}^H}F9U;^H0P)4?Pme|!;g}dFS*@rBXWwgu7GN+5Iaz@)f&9n-8L23Ws{rXwD~%SF&S>Z+J5babr+yX!Wcb(C*FnT#@)*x)!lxi%m?;>i{XQp6%TX~$~sjisKumuVW6pJ23WmDfG>o@?OElUEG$fLf@6gaY33fUI^8ZKl4{cpS`3KZ^eEjhIEmkXTp}xO7~_4DgQj2E33WMjGh7?LAlaCmsI+uTnvF5a>Q98o=|}mE-!tj!u{YGX$Uup8NkcAt@&AN-)z;qE6E7dTuSbnUi^=+O?GEK@DK40)z1(#*5;z0-x8J7o)b!+i29<Fh63I`heYE)kZaER;WU`r;ZQv*g_gHd5YaG7tc?_rG5d597pw9tgTv2lB${Echfv_eY#|dBem`vv|KXC3564aCU3*S--d0*mAXSeZ!64{}}oOFLAE`d>ib8SrMs^uZ&0+Ea$8+=Z$3~x9rBKHqOsQv94T08^WK?a>2vQA&ID>BCNir=VAdWfJ!GH;xV&*>8%D<vGl%rvX9VY1_RKOrqm#R;1xE^C@R0)vEHoarw%d$>G<L2l{GeEl>VTX}jjxo<$9c|%-&ZTomjmK91OMYn7u=_JT#_vH|D>smyhGi9${0r#V)BBu*Z9aH{wmToRS!4>o5TznKYEc`GZewGiM<-|%~BID3ay`TUmG(>596l}`Bw(BOD<4QkSm~eSl4W2SN^W{e;H6jWrvaK8(tQPg<G{FvjY}B4a(OHAO{Ff_6QN#jds81m3zdA|#7nbt?8w{8e)Gd|^S_#~H(jrHT_%_q`GD#vABrm(=sQlsZdVa5|QYl6`g<#HSbiz6t%X)z*L^Q<KJwPlz%O|@&QN;{vXOU*S=;ZWzn9%X1koy@g^f9oWE>#yfH}ae;ML3fNEipJ|1uzs~1WA@t=E&t0q;ij0sHda^VpK|WRjJK|aW+*>3ew0GYvG%{SiQ{Mbw}EMUR=0K$63jJFA}+&6Pb(Z6FNDpsFIbUhUBEaD<+khBDbZyYJ@k^4#0pE?5t)%7G<oJS-p0Fu!5Sq+&^vv(v8Y*6(F6Jc@3FqTiuYXG&w;JC%vkv+}>>1k|1NsxzQn$%t&fwnVTJKK7jB;Yw@oWX~0~Q<ac+=F)7EX2gp1SFWrpe)r8^_b_yz(=oLzyK|Nc5t>%moMBAV#l^B}Dm7y;c`g>i<x*|VU^}#()1FG~{3X>Mi0kza~Z|ai6xrQS*s#Fw;(KKq3mnd%<w6Rx{<pcgB*|qE4QwY_{Cb$3TXutpV{VzuvWSS|Swdx9ldV?OS7B>a<m2(eimPU9F!@3ce=4vHRzCK`(;BqArm#zoJbu#ooW`ME`uCH*|DqWPFQmUzrxtZokuxv?m>v6i3vqgoL_xo>;-k%paLF%)xl)I-c1H?Tx7H-t}zUV0%eg%b+LV2&|{z0aF9dstSxXT2~{4lVx9~m*0xdNSdjO^RWNahBo;Uvw-9VE<_iql&u-Hvvg^5t78aKaQXk?|h698TY>-&^6MRq8IXSaHdfhCbyh0-_JJC+JoN_q;`Pf;Ndk;iGVhCKV(I0Lig=>3=^c>5BE29z1^8fy$mGB-7_al!&wIw_AaGJ|H*IgG6m-OyLQ|6*1R?o)YoZje22uvbAPFnd%Hv*SC!*a_OjlNm;F4Xv8;;(2k@^RcU(FrCdrYlE(PhrT%WDR=7gRpqTkiAR+c`4tn1PxnA{!<nZRUFZTfNu24tDv2oKP*RQfvH%*q5mulUuUWR*C`JX^wAKrL-m~8q+VDNFD8au?Y&l&v>XZd&LjkA?G{EogBOiG>zR`CEZWu~=~&DfXo3b*n<q}c|+aA<|u<0DP4W|6IG;}&1rdulT^gZhSMo`OtRNQwthlb?c3jmgb729sy)*2dXx%XhCot7~(<(|T-p5;~-S?mPvc8pLXRZ8l5W%X*l#xOfWC^|z{h!-Z+v`ogrWKXhRlHh~P6Mtq~$lg_aD=7Wyr$YNp9?_ptK_lZ_d%1>r;#SvCbI)%rTDz0WrJqez}^36c7q)A<DOV6!ay}DIdnT#n)-*&1DfBMeTnSIA;vr)CvnY&cAS?U%l9&G7yv8pk(HY@g2y7&9;hL99!Y&C7$pR;;hGTZqBHfL=ir2X(J?WS_t&&`K&)3maQ5f<dq%dof&G+k*Z<Z<u4c>I>o$LxS>?*LT@9xcd)!td4I_*wSk{g%r=|G@2?t3{iqF2^e<WwT2XBrUJ<>&Y^&-<xeii_Z3KtH4^f-g;D*R<Od7o$I;kZQaF%|JT%7wHT)EQqUv&v(?udaT277=}v2}T1Iu6OHTTUbLP%gt66t@nn+3Y`rw>`ps+LI&u&W?m~y6oOELlOQUUtDtNE+BK~3GFF6Sx?h-3h|8JNnG&P2a=)%&n~gPLJYcPn@j|1F(Lg!P&fWfiJufEe;Lq;y3)EhOyOY1!Aw*V9ayiLf%}_nx4KX`{|F*uXce^5>lcJi`;iO+K!uj=T|uoYjq<d~;2t_R#`-2=|s}mT`IG)K#g;iA9b=kkhdAX)5rSXkvxukfknsIEe5RP{#@6TS_g6>$y%op0ahL@~TnUG>Gx2?jwu9gGXv<;vK{b$O!Q0Fb-~x>lubs=XO?&3Xwn<K5(!OcOP?$dh|3H!!5q^Mr8V48Jqtr7Cs%$8COds2a|C);V>KWlj1uQSBy~!W%dZEO-wpEq9r!z#&qb||H<?v`#&G}lsxma#~2+EO=omMR7VaPLAA1BElbzYLkk6U#&=;M7pug$r|3G-7=qjRr%?&Y<1Ti;I?8qSc4Sf{6Zzm;T+|+!*p*vqld$>W=;G7K!FgEUA)T4V>WxY(!&4y-X>LG<<#I?2#aj@2S9DkKK{*Z=i$$qcu^-ufWn=$rF&o5#ls13l3bu3InAuY=>)C0|0@RC6aVX;-UwB_x=P@L3IF}O^uJ~^JqF3kCSA10-2^4=X2}?^Ia6)&~5mVt4=Goqz<j@(KOEtKHOrr^gtR!;s;gZ!ydXkglkM9p_HlD7ElvwG;Wj+;oYIz*{XB*Xfxm9+VN_pCfb(Lo5I@i>MTz*@p+@4qkj!qAYF0+Zc)a{^L*y^vCw8PSzm17)i3(^y(rZh7KrFCO-ZZuIgcDsA!(Kh}MJFKV9')

# Initialise public package names after loading dependent modules.
exec(compile(_zlib.decompress(_base64.b85decode('c-nPPL2d&f47~FSE9X^zkW-{cc|%kohnOu2i;*FT`unoGxY?*Gw;7Lz8GGRgJ|Ik)rGmra@Ja)?FO*sam^f8(D3J#cnl;8R8;+9?qwXD9nyS>p!gdLzF(gt6Jt$RMGNxubQX;`h)}sqC)Nh-GeTcLfb*6N;!0L2L`95dMEf5OL!SHIIEVm2u%@}JjMr&aYX9Ml+-qY=dm0fKV_2$2D>96Q@1!dM-DB5&W>feTc1lm&vz1HieO}R#XnjdQYk3#')).decode("utf-8"), "<embedded wi_forecast/__init__.py>", "exec"), _PACKAGE.__dict__)

# ---- Original Streamlit UI (unchanged) ----
"""Water-injection forecast — deterministic AWPB profiles.

Replaces WI_profiles_gen_v7.2.py plus the Spotfire layer that sat downstream of it.
Run with:  streamlit run app.py
"""

import io
import json
import time
from dataclasses import asdict
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

from wi_forecast import (
    ForecastConfig, cascade as C, charts, event_spans,
    generate_facility_profile, generate_profiles, montecarlo as MC,
    prepare, read_workbook, report as RPT,
)

PROJECT = Path(__file__).parent

# Sidebar defaults come from ForecastConfig so editing config.py is
# enough to change what the app starts with.
DEFAULTS = ForecastConfig()

st.set_page_config(page_title="WI Forecast", page_icon="💧", layout="wide")


# --------------------------------------------------------------------- caching

def _cfg_key(cfg: ForecastConfig) -> str:
    d = asdict(cfg)
    d["start_date"] = cfg.start_date.isoformat()
    d["end_date"] = cfg.end_date.isoformat()
    d["decline_overrides"] = sorted(cfg.decline_overrides.items())
    d["enabled_event_classes"] = list(cfg.enabled_event_classes)
    return json.dumps(d, sort_keys=True)


def _cfg_from_key(key: str) -> ForecastConfig:
    d = json.loads(key)
    d["start_date"] = pd.Timestamp(d["start_date"])
    d["end_date"] = pd.Timestamp(d["end_date"])
    d["decline_overrides"] = dict(d["decline_overrides"])
    d["enabled_event_classes"] = tuple(d["enabled_event_classes"])
    return ForecastConfig(**d)


@st.cache_data(show_spinner=False)
def load_frames(data: bytes) -> dict[str, pd.DataFrame]:
    return read_workbook(io.BytesIO(data))


@st.cache_data(show_spinner="Generating profiles…")
def run_forecast(data: bytes, key: str) -> dict[str, pd.DataFrame]:
    cfg = _cfg_from_key(key)
    inputs = prepare(load_frames(data), cfg)

    profile = generate_profiles(inputs, cfg)
    facilities = generate_facility_profile(inputs, cfg)
    levels = C.classify_facilities(facilities)
    wide = C.build_wide_profile(profile, inputs.mapping,
                                horizon=(cfg.start_date, cfg.end_date))

    result = C.run_cascade(wide, levels, cfg)
    result["profile"] = profile
    result["facilities"] = levels
    result["wedges"] = C.wedges(wide)
    result["unmapped"] = C.unmapped_wells(wide, levels)
    result["spans"] = event_spans(inputs, cfg)
    result["mapping"] = inputs.mapping
    result["raw_facilities"] = inputs.facilities
    return result


def _dist_key(d: MC.Dist) -> list:
    return [d.kind, d.low, d.mode, d.high]


def _spec_key(spec: MC.MCSpec) -> str:
    return json.dumps({
        "n": spec.n_cases, "seed": spec.seed, "year": spec.report_year,
        "vrr": {k: _dist_key(v) for k, v in sorted(spec.vrr.items())},
        "vrr_mode": spec.vrr_mode,
        "vrr_field": _dist_key(spec.vrr_field),
        "well_cap": _dist_key(spec.well_cap),
        "decline": _dist_key(spec.decline),
        "decline_absolute": spec.decline_absolute,
        "facility_cap": _dist_key(spec.facility_cap),
        "oe": _dist_key(spec.oe),
        "shift": _dist_key(spec.schedule_shift),
    }, sort_keys=True)


@st.cache_data(show_spinner="Running Monte Carlo…", max_entries=8)
def run_monte_carlo(data: bytes, cfg_key: str, spec_key: str) -> dict:
    cfg = _cfg_from_key(cfg_key)
    inputs = prepare(load_frames(data), cfg)
    model = MC.build_model(inputs, cfg)

    raw = json.loads(spec_key)
    to_dist = lambda v: MC.Dist(v[0], float(v[1]), float(v[2]), float(v[3]))
    spec = MC.MCSpec(
        n_cases=raw["n"], seed=raw["seed"], report_year=raw["year"],
        vrr={k: to_dist(v) for k, v in raw["vrr"].items()},
        vrr_mode=raw["vrr_mode"],
        vrr_field=to_dist(raw["vrr_field"]),
        well_cap=to_dist(raw["well_cap"]),
        decline=to_dist(raw["decline"]),
        decline_absolute=raw["decline_absolute"],
        facility_cap=to_dist(raw["facility_cap"]),
        oe=to_dist(raw["oe"]),
        schedule_shift=to_dist(raw["shift"]),
    )
    started = time.perf_counter()
    out = MC.run(model, spec)
    out["elapsed"] = time.perf_counter() - started
    out["reservoirs"] = model.reservoirs
    out["n_wells"] = len(model.wells)
    out["n_events"] = len(model.ev_well)
    out["n_facilities"] = model.W2M.shape[0] + model.M2C.shape[0]
    return out


# --------------------------------------------------------------------- sidebar

def sidebar() -> tuple[bytes | None, ForecastConfig, str]:
    st.sidebar.title("💧 WI Forecast")

    upload = st.sidebar.file_uploader("Input workbook", type=["xlsx"])
    data = upload.getvalue() if upload is not None else None
    if data is not None:
        st.sidebar.caption(f"Using **{upload.name}**")

    page = st.sidebar.radio(
        "Output page",
        ["Total constrained", "Manifold profiles", "CPS profiles", "Wedges"],
        help="Chooses what the Outputs tab shows.",
    )

    st.sidebar.divider()
    with st.sidebar.expander("Horizon", expanded=False):
        start = st.date_input("Start", DEFAULTS.start_date)
        end = st.date_input("End", DEFAULTS.end_date)
        year = st.number_input("Reporting year", 2025, 2035,
                               DEFAULTS.report_year, step=1)

    with st.sidebar.expander("Operating efficiency", expanded=True):
        north = st.slider("North OE", 0.5, 1.0, DEFAULTS.north_oe, 0.01)
        south = st.slider("South OE", 0.5, 1.0, DEFAULTS.south_oe, 0.01)
        plant = st.slider("Plant OE", 0.5, 1.0, DEFAULTS.plant_oe, 0.01)
        vrr = st.slider("VRR multiplier (all reservoirs)", 0.5, 2.0,
                        DEFAULTS.vrr_multiplier, 0.05,
                        help="Scales the RMT target for every reservoir. "
                             "Spotfire's ${vrr1} only scaled Mishrif.")

    with st.sidebar.expander("Decline & capacity", expanded=False):
        use_settings = st.checkbox(
            "Use per-reservoir decline from SETTINGS sheet", value=False,
            help="The workbook carries a decline table the original script never read.")
        decline_mult = st.slider("Decline multiplier", 0.0, 3.0,
                                 DEFAULTS.decline_multiplier, 0.05)
        wellcap_mult = st.slider("Well capacity multiplier", 0.5, 2.0,
                                 DEFAULTS.well_cap_multiplier, 0.05)
        faccap_mult = st.slider("Facility capacity multiplier", 0.5, 2.0,
                                DEFAULTS.facility_cap_multiplier, 0.05)

    with st.sidebar.expander("Events", expanded=False):
        classes = st.multiselect(
            "Included event classes", ["NWD", "RWO", "PIC", "Rigless"],
            default=["NWD", "RWO", "PIC", "Rigless"])
        shift = st.slider("Shift all event dates (days)", -180, 365,
                          DEFAULTS.event_date_shift_days, 5,
                          help="Positive slips events later — the hook the "
                               "probabilistic layer will sample over.")

    cfg = ForecastConfig(
        start_date=pd.Timestamp(start), end_date=pd.Timestamp(end),
        north_oe=north, south_oe=south, plant_oe=plant, vrr_multiplier=vrr,
        use_settings_decline=use_settings, decline_multiplier=decline_mult,
        well_cap_multiplier=wellcap_mult, facility_cap_multiplier=faccap_mult,
        enabled_event_classes=tuple(classes), event_date_shift_days=shift,
        report_year=int(year),
    )
    return data, cfg, page


# ----------------------------------------------------------------------- pages

CHAIN = ["TOTAL_RMT_OE", "TOTAL_SUBSURFACE_AGREED", "TOTAL_IIC_TARGET",
         "TOTAL_IIC_END", "AWPB_INJECTION"]

# Demand basis: the reservoir's net need, or net plus the OE catch-up.
BASIS = {"RMT_OE": "TOTAL_RMT_OE", "RMT Net": "TOTAL_RMT"}
PLOT_CONFIG = {"displaylogo": False, "toImageButtonOptions": {"format": "png", "scale": 3}}


def plot(fig, **kwargs):
    """Every chart goes through here: theme=None keeps the WI template intact."""
    kwargs.setdefault("width", "stretch")
    kwargs.setdefault("config", PLOT_CONFIG)
    return st.plotly_chart(fig, theme=None, **kwargs)


def basis_radio(key: str, label: str = "Demand basis") -> str:
    return st.radio(label, list(BASIS), horizontal=True, key=key,
                    help="RMT Net = water the reservoir needs for its VRR. "
                         "RMT_OE = Net plus the OE catch-up uplift.")


# ----------------------------------------------------------------- inputs tab

def tab_inputs(res: dict, cfg: ForecastConfig, data: bytes | None = None) -> None:
    """What the user supplied, before any forecasting happens."""
    spans, mapping = res["spans"], res["mapping"]

    counts = st.columns(4)
    counts[0].metric("Wells mapped", f"{mapping.WELL_NAME.nunique():,}")
    counts[1].metric("Events", f"{len(spans):,}")
    counts[2].metric("Stations", f"{mapping.CPS.nunique():,}")
    counts[3].metric("Manifolds", f"{mapping.Manifold.nunique():,}")

    schedule, connections, tables = st.tabs(
        ["Event schedule", "Connectivity", "Raw sheets"])

    with schedule:
        _input_schedule(spans, cfg)
    with connections:
        _input_connectivity(mapping, data, cfg)
    with tables:
        sheet = st.selectbox("Sheet", ["Events", "Mapping", "Facilities"])
        frame = {"Events": spans, "Mapping": mapping,
                 "Facilities": res["raw_facilities"]}[sheet]
        st.dataframe(frame, width="stretch", hide_index=True)


def _input_schedule(spans, cfg: ForecastConfig) -> None:
    if spans.empty:
        st.info("No events in the workbook.")
        return

    opts = st.columns([1.3, 1.1, 1.1, 1.6, 0.9, 0.9])
    color_by = opts[0].radio("Colour by", ["EVENT_CLASS", "Reservoir"],
                             format_func=lambda c: "Event" if c == "EVENT_CLASS"
                             else "Reservoir", horizontal=True)
    group_by = opts[1].selectbox("Group lanes by", ["CPS", "Reservoir", "EVENT_CLASS", "None"],
                                 format_func=lambda g: "Event class" if g == "EVENT_CLASS" else g,
                                 help="Lanes cluster under a header per group.")
    sort_by = opts[2].selectbox("Sort lanes by", ["Start date", "Target added", "Well name"])
    classes = opts[3].multiselect("Classes", sorted(spans.EVENT_CLASS.unique()),
                                  default=sorted(spans.EVENT_CLASS.unique()))
    only_horizon = opts[4].toggle("Horizon only", value=False,
                                  help="Hide events starting after the forecast end date.")
    show_bars = opts[5].toggle("Active bars", value=True,
                               help="Thin bar for the period each event is active "
                                    "inside the horizon.")

    sel = spans[spans.EVENT_CLASS.isin(classes)]
    if only_horizon:
        sel = sel[sel.in_horizon]
    if sel.empty:
        st.info("Nothing matches that filter.")
        return

    inside = sel[sel.in_horizon]
    k = st.columns(4)
    k[0].metric("Events shown", f"{len(sel):,}")
    k[1].metric("Wells touched", f"{sel.WELL_NAME.nunique():,}")
    k[2].metric("Target brought on in horizon",
                f"{pd.to_numeric(inside.RMT_TARG, errors='coerce').sum():,.1f} mbd")
    k[3].metric("Busiest month", inside.START.dt.strftime("%b %Y").mode().iat[0]
                if len(inside) else "–")

    plot(charts.event_schedule(sel, color_by, "Intervention schedule",
                               horizon=(cfg.start_date, cfg.end_date),
                               group_by=None if group_by == "None" else group_by,
                               sort_by=sort_by, show_bars=show_bars))
    st.caption("Diamond = event date, its area scales with the target it brings on; "
               "hollow diamonds start after the horizon and contribute nothing. The "
               "faint bar is the period the event stays active inside the horizon "
               "(it runs to the next event on that well). The top panel is the "
               "cumulative target brought on. Click a legend item to hide a class.")

    plot(charts.event_histogram(sel, color_by))

    beyond = int((~spans.in_horizon).sum())
    if beyond:
        st.caption(f"{beyond} of {len(spans)} events start after "
                   f"{cfg.end_date:%d %b %Y}.")

    by_class = (sel.groupby("EVENT_CLASS")
                   .agg(events=("WELL_NAME", "size"),
                        wells=("WELL_NAME", "nunique"),
                        target_mbd=("RMT_TARG", "sum"),
                        first=("START", "min"), last=("START", "max"))
                   .reset_index())
    st.dataframe(by_class, width="stretch", hide_index=True,
                 column_config={"target_mbd": st.column_config.NumberColumn(
                     "Target added, mbd", format="%.1f")})


def _selected_nodes(event) -> list[str]:
    """Node ids from a plotly selection, tolerating shape differences."""
    points = getattr(getattr(event, "selection", None), "points", None)
    if not points:
        return []
    out = []
    for pt in points:
        cd = pt.get("customdata") if isinstance(pt, dict) else None
        if isinstance(cd, (list, tuple)):
            cd = cd[0] if cd else None
        if isinstance(cd, str):
            out.append(cd)
    return out


def _node_stats(g: dict, basis_label: str) -> dict[str, dict]:
    """Gap, demand and hover text for every node of the connectivity map."""
    b = "RMT+OE" if basis_label == "RMT_OE" else "RMT Net"
    out: dict[str, dict] = {}
    tot = g["totals"]
    gap_f = tot["FINAL"] - tot["BASIS"]
    out[charts.ROOT] = {"gap": gap_f, "demand": tot["BASIS"], "hover": (
        f"<b>FIELD</b><br>{b} {tot['BASIS']:,.1f} · Agreed {tot['AGREED']:,.1f} · "
        f"Final IIC {tot['FINAL']:,.1f} mbd<br>Total gap {gap_f:,.1f} mbd "
        f"({-gap_f / max(tot['BASIS'], 1e-9):.1%})")}
    for r in g["cps"].itertuples():
        gap = -(r.GAP1 + r.GAP2 + r.GAP3 + r.GAP4)
        use = r.CPS_INJ / r.CPS_CAP if r.CPS_CAP and np.isfinite(r.CPS_CAP) else np.nan
        out[f"cps:{r.CPS}"] = {"gap": gap, "demand": r.BASIS, "hover": (
            f"<b>{r.CPS}</b><br>{b} {r.BASIS:,.1f} · Agreed {r.AGREED:,.1f} · "
            f"IIC {r.FINAL:,.1f} mbd<br>Gap {gap:,.1f}: well {-r.GAP1:,.1f} · "
            f"manifold {-r.GAP2:,.1f} · CPS {-r.GAP3:,.1f}"
            + (f" · plant {-r.GAP4:,.1f}" if r.GAP4 else "")
            + (f"<br>Capacity {r.CPS_CAP:,.1f} mbd · {use:.0%} used" if use == use else ""))}
    for r in g["table"].itertuples():
        gap = r.WELL_GAP + r.MAN_GAP
        cap = f"{r.MF_CAP:,.1f}" if r.MF_CAP == r.MF_CAP else "no record"
        out[f"man:{r.FAC_MANIFOLD}"] = {"gap": gap, "demand": r.BASIS, "hover": (
            f"<b>{r.CPS} / {r.Manifold}</b><br>{b} {r.BASIS:,.1f} · Agreed "
            f"{r.TOTAL_SUBSURFACE_AGREED:,.1f} · Injected {r.TOTAL_IIC_TARGET:,.1f} mbd"
            f"<br>Gap {gap:,.1f}: well {r.WELL_GAP:,.1f} · manifold {r.MAN_GAP:,.1f}"
            f"<br>Manifold capacity {cap} mbd")}
    for r in g["wells"].itertuples():
        out[f"well:{r.WELL_NAME}"] = {"gap": r.WELL_GAP, "demand": r.BASIS, "hover": (
            f"<b>{r.WELL_NAME}</b> · {r.Reservoir}<br>{b} {r.BASIS:,.2f} · capacity "
            f"{r.TOTAL_WELL_CAPACITY:,.2f} · Agreed {r.TOTAL_SUBSURFACE_AGREED:,.2f} mbd"
            f"<br>Well gap {r.WELL_GAP:,.2f} mbd")}
    return out


def _input_connectivity(mapping, data: bytes | None = None,
                        cfg: ForecastConfig | None = None) -> None:
    expanded: set[str] = st.session_state.setdefault("mm_expanded", set())
    tree = charts.mindmap_tree(mapping)

    g, stats, basis_label = None, None, "RMT_OE"
    ctl = st.columns([1.3, 1.1, 0.8, 0.8, 0.8])
    if data is not None and cfg is not None:
        basis_label = ctl[0].radio("Gap measured against", list(BASIS), horizontal=True,
                                   index=1, key="mm_basis")
        plant = ctl[1].toggle("Include plant efficiency", value=False, key="mm_plant")
        try:
            field = run_forecast(data, _cfg_key(cfg))["field"]
            g = gap_analysis(data, _cfg_key(cfg), basis_label,
                             str(field.DATE.min().date()), str(field.DATE.max().date()), plant)
            stats = _node_stats(g, basis_label)
        except Exception as exc:                       # map still works without gaps
            st.caption(f"Gap colouring unavailable: {exc}")
    if ctl[2].button("Expand stations"):
        expanded.update(tree[charts.ROOT])
        st.session_state.pop("mm_last", None)
    if ctl[3].button("Expand all"):
        expanded.update(k for k, v in tree.items() if v)
        st.session_state.pop("mm_last", None)
    if ctl[4].button("Collapse all"):
        expanded.clear()
        st.session_state.pop("mm_last", None)

    bname = "RMT+OE" if basis_label == "RMT_OE" else "RMT Net"
    if g is not None:
        tot = g["totals"]
        k = st.columns(4)
        worst_c = g["cps"].assign(T=lambda d: d.GAP1 + d.GAP2 + d.GAP3 + d.GAP4).nlargest(1, "T")
        worst_m = g["table"].assign(T=lambda d: -(d.WELL_GAP + d.MAN_GAP)).nlargest(1, "T")
        k[0].metric(f"Field gap vs {bname}", f"{tot['BASIS'] - tot['FINAL']:,.1f} mbd",
                    f"{(tot['BASIS'] - tot['FINAL']) / max(tot['BASIS'], 1e-9):.1%} of demand",
                    delta_color="off")
        if len(worst_c):
            k[1].metric("Largest CPS gap", str(worst_c.CPS.iat[0]), f"{worst_c['T'].iat[0]:,.1f} mbd",
                        delta_color="off")
        if len(worst_m):
            k[2].metric("Largest manifold gap",
                        f"{worst_m.CPS.iat[0]} / {worst_m.Manifold.iat[0]}",
                        f"{worst_m['T'].iat[0]:,.1f} mbd", delta_color="off")
        k[3].metric("Wells short of basis",
                    f"{int((g['wells'].WELL_GAP < -0.05).sum())} of {len(g['wells'])}",
                    f"{g['wells'].WELL_GAP.clip(upper=0).sum():,.1f} mbd", delta_color="off")

    event = plot(charts.mindmap(mapping, expanded, stats, bname),
                 key="mindmap", on_select="rerun")

    # A click keeps its selection across reruns, so only act when it changes.
    picked = _selected_nodes(event)
    signature = tuple(sorted(picked))
    if picked and signature != st.session_state.get("mm_last"):
        st.session_state["mm_last"] = signature
        for node in picked:
            if not tree.get(node):
                continue                      # a well has nothing to open
            expanded.symmetric_difference_update({node})
        st.rerun()

    st.caption("Click a node to open or close it. Labels show the average gap to the basis "
               "over the whole forecast (well + manifold for a manifold; well + manifold + "
               "CPS for a station); ✓ means no gap. Period averages, same numbers as the "
               "WI SYSTEM GAP tab.")

    if g is not None:
        plot(charts.gap_treemap(g["cps"], g["table"], g["wells"], bname), key="gap_treemap")
        left, right = st.columns(2)
        with left:
            st.markdown(f"**Top manifold gaps vs {bname}**")
            tm = g["table"].assign(Gap=lambda d: d.WELL_GAP + d.MAN_GAP).nsmallest(10, "Gap")
            st.dataframe(tm[["CPS", "Manifold", "BASIS", "TOTAL_SUBSURFACE_AGREED",
                             "WELL_GAP", "MAN_GAP", "Gap"]].rename(columns={
                                 "BASIS": bname, "TOTAL_SUBSURFACE_AGREED": "Agreed",
                                 "WELL_GAP": "Well gap", "MAN_GAP": "Manifold gap"})
                         .style.format(precision=1)
                         .background_gradient(subset=["Gap"], cmap="OrRd_r"),
                         width="stretch", hide_index=True)
        with right:
            st.markdown(f"**Top well gaps vs {bname}**")
            tw = g["wells"].nsmallest(10, "WELL_GAP")
            st.dataframe(tw[["WELL_NAME", "CPS", "Manifold", "Reservoir", "BASIS",
                             "TOTAL_WELL_CAPACITY", "WELL_GAP"]].rename(columns={
                                 "WELL_NAME": "Well", "BASIS": bname,
                                 "TOTAL_WELL_CAPACITY": "Well capacity", "WELL_GAP": "Well gap"})
                         .style.format(precision=2)
                         .background_gradient(subset=["Well gap"], cmap="OrRd_r"),
                         width="stretch", hide_index=True)

    norm = lambda x: str(x).replace(" ", "")
    view = mapping.copy()
    view["MANIFOLD"] = view.CPS.map(norm) + "_" + view.Manifold.map(norm)
    open_cps = {n.split(":", 1)[1] for n in expanded if n.startswith("cps:")}
    open_man = {n.split(":", 1)[1] for n in expanded if n.startswith("man:")}
    with st.expander("Well list"):
        if open_cps or open_man:
            view = view[view.CPS.map(norm).isin(open_cps) | view.MANIFOLD.isin(open_man)]
            st.markdown(f"**{len(view)} well(s) in the open branches**")
        else:
            st.markdown(f"**{len(view)} well(s) in total**")
        st.dataframe(
            view[["WELL_NAME", "CPS", "Manifold", "Reservoir", "Location", "Status"]],
            width="stretch", hide_index=True)


def _chain_steps(df: pd.DataFrame, basis_col: str, plant_label: bool = True) -> list[dict]:
    """Flying-brick steps for the field chain, starting from the chosen basis."""
    b = df[basis_col].mean()
    agreed = df["TOTAL_SUBSURFACE_AGREED"].mean()
    man = df["TOTAL_IIC_TARGET"].mean()
    has_cps = "TOTAL_IIC_END" in df
    cps = df["TOTAL_IIC_END"].mean() if has_cps else man
    S = charts.STAGE
    steps = [
        {"step": "RMT Net" if basis_col == "TOTAL_RMT" else "RMT_OE", "value": b,
         "kind": "total", "color": S["RMT_NET"] if basis_col == "TOTAL_RMT" else S["RMT_OE"]},
        {"step": "Well deferment", "value": agreed - b, "kind": "delta", "color": S["WELL_LOSS"]},
        {"step": "Manifold deferment", "value": man - agreed, "kind": "delta", "color": S["MAN_LOSS"]},
    ]
    if has_cps:
        steps.append({"step": "CPS deferment", "value": cps - man, "kind": "delta",
                      "color": S["CPS_LOSS"]})
    if plant_label and "AWPB_INJECTION" in df:
        awpb = df["AWPB_INJECTION"].mean()
        steps += [{"step": "Plant efficiency", "value": awpb - cps, "kind": "delta",
                   "color": S["PLANT_LOSS"]},
                  {"step": "AWP&B injection", "value": awpb, "kind": "total", "color": S["FINAL"]}]
    else:
        steps += [{"step": "Constrained rate", "value": cps, "kind": "total", "color": S["FINAL"]}]
    return steps


def _bricks(df: pd.DataFrame, basis_col: str, title: str, **kw):
    net, oe = df["TOTAL_RMT"].mean(), df["TOTAL_RMT_OE"].mean()
    extra = ({"catch_up": oe - net} if basis_col == "TOTAL_RMT"
             else {"split_first": (net, oe - net)})
    return charts.flying_bricks(_chain_steps(df, basis_col, **kw), title, **extra)


def page_total(res: dict, cfg: ForecastConfig) -> None:
    field = res["field"]
    yr = field[field.DATE.dt.year == cfg.report_year]
    if yr.empty:
        st.warning(f"No data in {cfg.report_year}.")
        return

    basis_label = basis_radio("out_basis")
    bcol = BASIS[basis_label]
    avg = yr[["TOTAL_RMT", "TOTAL_RMT_OE", *CHAIN[1:]]].mean()
    base = avg[bcol]

    cols = st.columns(5)
    shown = [bcol, *CHAIN[1:]]
    names = {bcol: f"{basis_label} demand"}
    for col, name in zip(cols, shown):
        col.metric(names.get(name, charts.LABELS.get(name, name)), f"{avg[name]:,.1f}",
                   None if name == bcol else f"{avg[name] / base - 1:+.1%} vs {basis_label}",
                   delta_color="off" if name == bcol else "normal")

    plot(charts.chain_area(yr, bcol, f"Field constraint chain vs {basis_label} — "
                                     f"{cfg.report_year}"))
    st.caption("Each coloured band is what one stage costs on that day: orange is the "
               "well deferment against the chosen basis, yellow the manifold, red the "
               "CPS, grey the plant efficiency; the green area is AWP&B injection.")

    left, right = st.columns([3, 2])
    with left:
        plot(_bricks(yr, bcol, f"Deferment flying bricks vs {basis_label} — {cfg.report_year}"))
    with right:
        losses = pd.DataFrame({
            "Step": ["Well capacity", "Manifold capacity", "CPS capacity", "Plant efficiency"],
            "Loss, mbd": [
                avg.TOTAL_SUBSURFACE_AGREED - base,
                avg.TOTAL_IIC_TARGET - avg.TOTAL_SUBSURFACE_AGREED,
                avg.TOTAL_IIC_END - avg.TOTAL_IIC_TARGET,
                avg.AWPB_INJECTION - avg.TOTAL_IIC_END,
            ]})
        losses[f"% of {basis_label}"] = losses["Loss, mbd"] / base * 100
        losses.loc[len(losses)] = ["Total", losses["Loss, mbd"].sum(),
                                   losses["Loss, mbd"].sum() / base * 100]
        st.markdown(f"**Where the {basis_label} target goes — {cfg.report_year} average**")
        st.dataframe(losses.style.format({"Loss, mbd": "{:,.1f}",
                                          f"% of {basis_label}": "{:,.1f}%"})
                     .background_gradient(subset=["Loss, mbd"], cmap="OrRd_r"),
                     width="stretch", hide_index=True)
        st.caption(f"RMT Net {avg.TOTAL_RMT:,.1f} mbd + catch-up "
                   f"{avg.TOTAL_RMT_OE - avg.TOTAL_RMT:,.1f} = RMT_OE "
                   f"{avg.TOTAL_RMT_OE:,.1f} mbd.")


def page_level(res: dict, cfg: ForecastConfig, level: str) -> None:
    """Shared renderer for the manifold and CPS pages.

    One panel per entity - a trellis - so every manifold or CPS can be read on
    its own axes while staying on a single page.
    """
    if level == "manifold":
        df, key, cap = res["manifold"], "FAC_MANIFOLD", "CAP-OE"
        title_name, default_cols, value = "Manifold", 4, "TOTAL_IIC_TARGET"
        series = ["TOTAL_RMT_OE", "TOTAL_SUBSURFACE_AGREED", "TOTAL_IIC_TARGET", cap]
        chain = ["TOTAL_RMT_OE", "TOTAL_SUBSURFACE_AGREED", "TOTAL_IIC_TARGET"]
        gap = "Manifold-AGREED-Capacity_Gap"
    else:
        df, key, cap = res["cps"], "CPS", "CAP-OE_CPS"
        title_name, default_cols, value = "CPS", 3, "TOTAL_IIC_END"
        series = ["TOTAL_RMT_OE", "TOTAL_SUBSURFACE_AGREED", "TOTAL_IIC_TARGET",
                  "TOTAL_IIC_END", cap]
        chain = ["TOTAL_RMT_OE", "TOTAL_SUBSURFACE_AGREED", "TOTAL_IIC_TARGET",
                 "TOTAL_IIC_END"]
        gap = "CPS-AGREED_TARG-capacity_gap"

    yr = df[df.DATE.dt.year == cfg.report_year]
    if yr.empty:
        st.warning(f"No data in {cfg.report_year}.")
        return

    names = sorted(yr[key].dropna().unique())
    chosen = st.multiselect(key, names, default=names)
    sel = yr[yr[key].isin(chosen)]
    if sel.empty:
        st.info(f"Select at least one {key}.")
        return

    opts = st.columns([1, 1, 4])
    ncols = opts[0].slider("Columns", 1, 6, default_cols, key=f"cols_{level}")
    shared = opts[1].checkbox("Shared y-axis", value=False, key=f"sy_{level}",
                              help="Lock every panel to the same scale for "
                                   "direct comparison.")

    lvl_basis = basis_radio(f"basis_{level}", "Waterfall basis")
    left, right = st.columns([3, 2])
    with left:
        plot(
            charts.trellis(sel, key, series,
                           f"{title_name} profiles — {cfg.report_year}",
                           dashed=(cap,), filled=(value,),
                           ncols=ncols, shared_y=shared))
    with right:
        plot(
            _bricks(sel.groupby("DATE").sum(numeric_only=True).reset_index(),
                    BASIS[lvl_basis],
                    f"{title_name} waterfall vs {lvl_basis} — {cfg.report_year}",
                    plant_label=False))

    st.subheader(f"Where capacity binds — {cfg.report_year}")
    table = C.constraint_table(sel, key, cap, value)
    total = pd.DataFrame([{
        key: "ALL SELECTED",
        "days_capacity": int((sel.groupby("DATE")[cap].sum().lt(
            sel.groupby("DATE")["TOTAL_SUBSURFACE_AGREED"].sum())).sum()),
        "rate_capacity": table["rate_capacity"].sum(),
        "days_rmt": int((sel.groupby("DATE")[value].sum().lt(
            sel.groupby("DATE")["TOTAL_RMT_OE"].sum())).sum()),
        "rate_rmt": table["rate_rmt"].sum(),
    }])
    display = pd.concat([total, table], ignore_index=True).rename(columns={
        key: title_name,
        "days_capacity": "Days capacity-constrained",
        "rate_capacity": "Deferred vs agreed, mbd",
        "days_rmt": "Days below RMT target",
        "rate_rmt": "Shortfall vs RMT_OE, mbd"})
    st.dataframe(display.round(2), width="stretch", hide_index=True)
    st.caption(
        "*Days capacity-constrained* counts days the agreed target exceeded "
        "capacity, and *Deferred vs agreed* is that shortfall spread over every "
        "day of the period, so it reads as an annual average rate. The RMT "
        "columns compare the same constrained rate against the reservoir target, "
        "so they also carry whatever the wells themselves could not take — which "
        "is why those days are almost always the full period.")
    if level == "cps":
        st.caption(
            "At station level both columns measure against the **agreed** "
            "target, not against what the manifolds already removed upstream. "
            "That answers *would this station have constrained the wells on its "
            "own*, so it will not match the incremental CPS step in the "
            "waterfall, which is near zero.")


def _level_waterfall(sel: pd.DataFrame, cap: str, basis: str = "TOTAL_RMT_OE") -> pd.DataFrame:
    daily = sel.groupby("DATE").sum(numeric_only=True)
    rmt_oe = daily["TOTAL_RMT_OE"].mean()
    agreed = daily["TOTAL_SUBSURFACE_AGREED"].mean()
    iic_t = daily["TOTAL_IIC_TARGET"].mean()
    rows = [
        {"step": "RMT_OE", "value": rmt_oe, "kind": "total"},
        {"step": "Well Cap. Const", "value": agreed - rmt_oe, "kind": "delta"},
        {"step": "Man Cap. Const", "value": iic_t - agreed, "kind": "delta"},
    ]
    if "TOTAL_IIC_END" in daily:
        iic_e = daily["TOTAL_IIC_END"].mean()
        rows.append({"step": "CPS Const", "value": iic_e - iic_t, "kind": "delta"})
        rows.append({"step": "Constrained rate", "value": iic_e, "kind": "total"})
    else:
        rows.append({"step": "Constrained rate", "value": iic_t, "kind": "total"})
    return pd.DataFrame(rows)


def wedges_for(res: dict, basis: str = "TOTAL_RMT_OE") -> pd.DataFrame:
    """Event-class build-up of the agreed target with Future Options vs the basis.

    Future Options = basis - total agreed, clipped at zero: the part of the
    RMT Net (or RMT_OE) demand that no current or planned well delivers.
    """
    wide = res["well"]
    cols = {cls: f"{cls}.AGREED_TARG" for cls in C.EVENT_CLASSES}
    out = (wide.groupby("DATE")[[*cols.values(), "TOTAL_RMT", "TOTAL_RMT_OE"]]
               .sum().reset_index().rename(columns={v: k for k, v in cols.items()}))
    out["Future Options"] = (out[basis] - out[list(C.EVENT_CLASSES)].sum(axis=1)).clip(lower=0)
    return out


def page_wedges(res: dict, cfg: ForecastConfig) -> None:
    basis_label = basis_radio("wedge_basis")
    bcol = BASIS[basis_label]
    w = wedges_for(res, bcol)
    yr = w[w.DATE.dt.year == cfg.report_year]
    if yr.empty:
        st.warning(f"No data in {cfg.report_year}.")
        return

    classes = list(C.EVENT_CLASSES) + ["Future Options"]
    avg = yr[classes].mean()
    base = yr[bcol].mean()

    cols = st.columns(len(classes) + 1)
    for col, name in zip(cols, classes):
        col.metric(name, f"{avg[name]:,.1f}", f"{avg[name] / base:.1%} of {basis_label}",
                   delta_color="off")
    cols[-1].metric(f"{basis_label} demand", f"{base:,.1f}",
                    f"agreed covers {avg[list(C.EVENT_CLASSES)].sum() / base:.1%}",
                    delta_color="off")

    plot(charts.wedge_area(yr, classes, f"Agreed target build-up vs {basis_label} — "
                                        f"{cfg.report_year}", reference=bcol))
    st.caption(f"Future Options is the part of the {basis_label} demand that the base wells "
               "and the planned NWD / RWO / PIC / Rigless work do not deliver.")

    plot(_wedge_bricks(res, cfg, bcol))


def _wedge_bricks(res: dict, cfg: ForecastConfig, bcol: str = "TOTAL_RMT_OE"):
    steps = _wedge_steps(res, cfg, bcol).to_dict("records")
    label = "RMT Net" if bcol == "TOTAL_RMT" else "RMT_OE"
    for s_ in steps:
        if s_["step"] == label:
            s_["color"] = charts.STAGE["RMT_NET"] if bcol == "TOTAL_RMT" else charts.STAGE["RMT_OE"]
        elif s_["step"] == "Total agreed":
            s_["color"] = charts.STAGE["AGREED"]
        else:
            s_["color"] = charts.COLORS.get(s_["step"], "#94a3b8")
    return charts.flying_bricks(steps, f"Wedges: base + activities → {label} — "
                                       f"{cfg.report_year}", percent_of=steps[-1]["value"])


# --------------------------------------------------------- probabilistic tab

DIST_HELP = ("Low / Mode / High are read per distribution. Fixed uses Mode only. "
             "Uniform ignores Mode. Normal centres on Mode with the range at "
             "+/- 3 standard deviations, truncated. PERT is a smoother triangular.")


def _dist_inputs(label: str, key: str, default: MC.Dist, step: float,
                 fmt: str = "%.2f", help_text: str | None = None) -> MC.Dist:
    """Distribution type plus its three points, on one row."""
    st.markdown(f"**{label}**")
    if help_text:
        st.caption(help_text)
    cols = st.columns([1.4, 1, 1, 1])
    kind = cols[0].selectbox("Distribution", MC.DISTRIBUTIONS, key=f"{key}_kind",
                             index=MC.DISTRIBUTIONS.index(default.kind),
                             label_visibility="collapsed")
    low = cols[1].number_input("Low", value=float(default.low), step=step,
                               format=fmt, key=f"{key}_low")
    mode = cols[2].number_input("Mode", value=float(default.mode), step=step,
                                format=fmt, key=f"{key}_mode")
    high = cols[3].number_input("High", value=float(default.high), step=step,
                                format=fmt, key=f"{key}_high")
    return MC.Dist(kind, low, mode, high)


def _vrr_editor(reservoirs: list[str]) -> tuple[dict[str, MC.Dist], str, MC.Dist]:
    """VRR inputs, plus how widely one draw is shared.

    The sharing choice drives the result more than the distribution does:
    independent draws across hundreds of wells average out and barely move the
    field total, while a single field-wide draw carries straight through.
    """
    st.markdown("**VRR multiplier**")
    mode = st.radio(
        "Apply the draw", MC.VRR_MODES, index=MC.VRR_MODES.index(MC.VRR_PER_RESERVOIR),
        format_func=lambda m: MC.VRR_MODE_LABELS[m], horizontal=True, key="pw_vrr_mode",
        help="Per well: every well draws its own multiplier, which mostly "
             "averages out across the field. Per reservoir: one draw shared by "
             "every well in that reservoir. Whole field: one draw shared by "
             "every well, so the full range reaches the total.")

    if mode == MC.VRR_PER_CASE:
        st.caption("One multiplier per case, applied to every well in the field.")
        field_dist = _dist_inputs("VRR multiplier, field-wide", "pw_vrr_field",
                                  MC.Dist("PERT", 0.95, 1.0, 1.05), 0.05)
        return {}, mode, field_dist

    st.caption("Scales the RMT target of every well in that reservoir."
               + (" Each well draws separately." if mode == MC.VRR_PER_WELL
                  else " One draw per reservoir per case."))
    frame = pd.DataFrame([
        {"Reservoir": r, "Distribution": "Fixed", "Low": 1.0, "Mode": 1.0, "High": 1.0}
        for r in reservoirs])

    edited = st.data_editor(
        frame, key="vrr_editor", width="stretch", hide_index=True,
        column_config={
            "Reservoir": st.column_config.TextColumn(disabled=True),
            "Distribution": st.column_config.SelectboxColumn(
                options=list(MC.DISTRIBUTIONS), required=True),
            "Low": st.column_config.NumberColumn(format="%.2f", step=0.05),
            "Mode": st.column_config.NumberColumn(format="%.2f", step=0.05),
            "High": st.column_config.NumberColumn(format="%.2f", step=0.05),
        })
    table = {row.Reservoir: MC.Dist(row.Distribution, row.Low, row.Mode, row.High)
             for row in edited.itertuples()}
    return table, mode, MC.Dist()


def tab_probabilistic(data: bytes, cfg: ForecastConfig, res: dict) -> None:
    reservoirs = sorted({str(r) for r in res["mapping"]["Reservoir"].dropna().unique()})

    st.caption("Every multiplier is drawn per entity, not once for the field: "
               "each well gets its own capacity and decline draw, each facility "
               "its own capacity draw, each event its own slip.")

    days = len(pd.date_range(max(cfg.start_date,
                                 pd.Timestamp(f"{cfg.report_year}-01-01")),
                             min(cfg.end_date,
                                 pd.Timestamp(f"{cfg.report_year}-12-31"))))
    if days < 365:
        st.info(f"The horizon covers only {days} days of {cfg.report_year}, so "
                f"every annual average on this tab is the mean over those days, "
                f"not a full year.")

    left, right = st.columns([3, 1])

    with left:
        with st.expander("Uncertainties", expanded=True):
            vrr, vrr_mode, vrr_field = _vrr_editor(reservoirs)
            st.divider()
            well_cap = _dist_inputs(
                "Well capacity multiplier", "pw_cap", MC.Dist("PERT", 0.8, 1.0, 1.2),
                0.05, help_text="Applied per well to WELL_CAP, base and events.")
            st.divider()
            absolute = st.checkbox(
                "Treat decline as an absolute value rather than a multiplier",
                value=False, key="pw_decl_abs",
                help="Off: the draw scales the workbook DECLINE. "
                     "On: the draw replaces it, as a fraction per year.")
            decline = _dist_inputs(
                "Well decline", "pw_decl",
                MC.Dist("Triangular", 0.05, 0.06, 0.10) if absolute
                else MC.Dist("PERT", 0.7, 1.0, 1.5),
                0.01, fmt="%.3f", help_text="Drawn per well.")
            st.divider()
            fac_cap = _dist_inputs(
                "Facility capacity multiplier", "pw_fac",
                MC.Dist("PERT", 0.9, 1.0, 1.05), 0.05,
                help_text="Drawn per manifold and per station.")
            st.divider()
            if not (cfg.north_oe == cfg.south_oe == cfg.plant_oe):
                st.warning(
                    f"The sidebar has North {cfg.north_oe:.2f}, South "
                    f"{cfg.south_oe:.2f} and Plant {cfg.plant_oe:.2f}. The "
                    f"probabilistic OE is a single value applied to all three, "
                    f"so results here will not line up with the Outputs tab "
                    f"until those three match.")
            oe = _dist_inputs(
                "Operating efficiency", "pw_oe",
                MC.Dist("PERT", round(cfg.plant_oe - 0.06, 2), cfg.plant_oe,
                        round(cfg.plant_oe + 0.06, 2)),
                0.01, help_text="One draw per case, replacing North, South and "
                                "plant OE together. Set it to Fixed at the "
                                "sidebar value to reproduce the deterministic case.")
            st.divider()
            shift = _dist_inputs(
                "Schedule slip, days", "pw_shift",
                MC.Dist("Triangular", 0.0, 0.0, 90.0), 5.0, fmt="%.0f",
                help_text="Drawn per event. Positive slips the activity later.")
            st.caption(DIST_HELP)

    with right:
        st.markdown("**Run**")
        n_cases = st.number_input("Cases", 10, 5000, 250, step=50, key="pw_n")
        seed = st.number_input("Seed", 0, 10**6, 0, step=1, key="pw_seed",
                               help="Same seed and settings reproduce a run exactly.")
        go_now = st.button("Run Monte Carlo", type="primary")

    spec = MC.MCSpec(n_cases=int(n_cases), seed=int(seed),
                     report_year=cfg.report_year, vrr=vrr, vrr_mode=vrr_mode,
                     vrr_field=vrr_field, well_cap=well_cap,
                     decline=decline, decline_absolute=absolute,
                     facility_cap=fac_cap, oe=oe, schedule_shift=shift)
    key = _spec_key(spec)
    if go_now:
        st.session_state["mc_key"] = key

    if st.session_state.get("mc_key") is None:
        st.info("Set the uncertainties, then press **Run Monte Carlo**.")
        return
    if st.session_state["mc_key"] != key:
        st.warning("Settings have changed since the last run - press "
                   "**Run Monte Carlo** to refresh.")

    out = run_monte_carlo(data, _cfg_key(cfg), st.session_state["mc_key"])
    st.session_state["mc_result"] = out
    _render_mc(out, res, cfg)


LEVEL_LABELS = {"field": "Field", "manifold": "Manifold", "cps": "CPS"}


def _profile_view(out: dict, cfg: ForecastConfig, det_field: pd.DataFrame,
                  res: dict) -> None:
    """Probabilistic profile at whichever level the user wants."""
    note = out.get("facility_note")
    stored = out.get("manifold_daily") is not None

    levels = list(MC.FAN_LEVELS) if stored else ["field"]
    controls = st.columns([1.3, 2.7])
    level = controls[0].radio("Level", levels,
                              format_func=lambda l: LEVEL_LABELS[l],
                              horizontal=True, key="mc_fan_level")
    if note:
        st.warning(note)

    if level == "field":
        metric = controls[1].selectbox(
            "Metric", MC.METRICS, index=MC.METRICS.index("AWPB_INJECTION"),
            format_func=lambda m: charts.LABELS.get(m, m), key="mc_fan_metric")
        band = MC.fan(out, metric)
        det_series = None
        if metric in det_field.columns:
            det_series = (det_field.set_index("DATE")[metric]
                          .reindex(band["DATE"]).to_numpy())
        title = (f"{charts.LABELS.get(metric, metric)} — "
                 f"min / P10 / P50 / P90 / max through {cfg.report_year}")
        colour_key = metric
    else:
        names = MC.facility_names(out, level)
        chosen = controls[1].multiselect(
            LEVEL_LABELS[level], names, default=names, key=f"mc_fan_{level}")
        if not chosen:
            st.info(f"Select at least one {LEVEL_LABELS[level].lower()}.")
            return
        band = MC.fan_facilities(out, level, chosen)
        det_series = _deterministic_facility(res, cfg, level, chosen, band["DATE"])
        metric = ("TOTAL_IIC_TARGET" if level == "manifold" else "TOTAL_IIC_END")
        scope = ("all" if len(chosen) == len(names) else f"{len(chosen)} of {len(names)}")
        title = (f"{charts.LABELS[metric]} — {scope} "
                 f"{LEVEL_LABELS[level].lower()}s, {cfg.report_year}")
        colour_key = metric

    plot(
        charts.fan_chart(band, colour_key, title, deterministic=det_series))

    st.caption("Bands are taken across cases on each day — the inner one is "
               "P10-P90, the outer the full min-max of every case run. They are "
               "a spread of daily rates, not individual realisations: no single "
               "case follows the max line all year, and the case that sets the "
               "minimum on one day is rarely the one that sets it on the next.")
    if level != "field":
        st.caption("Cases are summed over the selection first and percentiles "
                   "taken afterwards, so this is the spread of the group as a "
                   "whole rather than the sum of each facility's own P90.")

    summary = pd.DataFrame([{
        "Annual average, mbd": "value",
        "Min": band["min"].mean(), "P10": band["low"].mean(),
        "P50": band["p50"].mean(), "Mean": band["mean"].mean(),
        "P90": band["high"].mean(), "Max": band["max"].mean(),
    }]).drop(columns="Annual average, mbd")
    st.dataframe(summary.round(1), width="stretch", hide_index=True)


def _deterministic_facility(res: dict, cfg: ForecastConfig, level: str,
                            chosen: list[str], dates) -> np.ndarray | None:
    """The deterministic curve for the same selection, for the reference line."""
    key, column = (("FAC_MANIFOLD", "TOTAL_IIC_TARGET") if level == "manifold"
                   else ("CPS", "TOTAL_IIC_END"))
    df = res.get(level)
    if df is None or key not in df.columns:
        return None
    sel = df[(df.DATE.dt.year == cfg.report_year) & (df[key].isin(chosen))]
    if sel.empty:
        return None
    daily = sel.groupby("DATE")[column].sum()
    return daily.reindex(dates).to_numpy()


def _render_mc(out: dict, res: dict, cfg: ForecastConfig) -> None:
    results = out["results"]
    det_field = res["field"]
    det_field = det_field[det_field.DATE.dt.year == cfg.report_year]
    deterministic = {m: det_field[m].mean() for m in MC.METRICS
                     if m in det_field.columns}

    elapsed = max(out["elapsed"], 1e-6)
    st.success(f"{len(results):,} cases in {out['elapsed']:.1f}s "
               f"({len(results) / elapsed:,.0f} cases/s) - "
               f"{out['n_wells']} wells, {out['n_events']} events and "
               f"{out['n_facilities']} facilities sampled per case")

    summary = MC.summarise(results)
    summary.insert(1, "Deterministic",
                   [deterministic.get(m, float("nan")) for m in summary["Metric"]])
    summary["Metric"] = [charts.LABELS.get(m, m) for m in summary["Metric"]]
    st.dataframe(summary.round(1), width="stretch", hide_index=True)

    awpb = results["AWPB_INJECTION"].to_numpy()
    p10, p50, p90 = np.percentile(awpb, [10, 50, 90])
    cols = st.columns(4)
    cols[0].metric("AWP&B P10", f"{p10:,.1f}")
    cols[1].metric("AWP&B P50", f"{p50:,.1f}")
    cols[2].metric("AWP&B P90", f"{p90:,.1f}")
    cols[3].metric("P90 - P10", f"{p90 - p10:,.1f}")

    profile_tab, waterfall_tab, tornado_tab, hist_tab = st.tabs(
        ["Profile", "Waterfall", "Tornado", "Histograms"])

    with profile_tab:
        _profile_view(out, cfg, det_field, res)

    with waterfall_tab:
        wf = MC.waterfall_stats(results)
        plot(
            charts.waterfall_uncertainty(
                wf, f"Deferment chain with uncertainty - {cfg.report_year}"))
        st.caption("Bar labels are the mean step size. Whiskers show the "
                   "P10-P90 of each brick edge.")
        show = wf[["step", "delta_mean", "delta_low", "delta_high",
                   "bottom_mean", "top_mean"]].rename(columns={
                       "step": "Step", "delta_mean": "Mean", "delta_low": "P10",
                       "delta_high": "P90", "bottom_mean": "Bottom",
                       "top_mean": "Top"})
        st.dataframe(show.round(1), width="stretch", hide_index=True)

    with tornado_tab:
        t_metric = st.selectbox(
            "Metric", MC.METRICS, index=MC.METRICS.index("AWPB_INJECTION"),
            format_func=lambda m: charts.LABELS.get(m, m), key="mc_tor_metric")
        stats = MC.tornado_stats(out, metric=t_metric)
        if stats.empty:
            st.info("Nothing to rank - every input is currently Fixed.")
        else:
            plot(
                charts.tornado(
                    stats, f"What moves {charts.LABELS.get(t_metric, t_metric)} - "
                           f"{cfg.report_year}"))
            st.caption("Each bar is the effect of moving that input from its own "
                       "P10 to its P90 with the others held at their mean, taken "
                       "from a regression across the cases. Green raises the "
                       "forecast, red lowers it.")
            st.dataframe(
                stats.sort_values("abs_swing", ascending=False)[
                    ["driver", "low", "high", "swing", "corr"]]
                .rename(columns={"driver": "Driver", "low": "At input P10",
                                 "high": "At input P90", "swing": "Swing",
                                 "corr": "Rank corr"}).round(2),
                width="stretch", hide_index=True)

    with hist_tab:
        plot(
            charts.histograms(results, MC.METRICS, deterministic=deterministic))
        st.caption("Black lines mark P10 / P50 / P90. The red dashed line is the "
                   "deterministic case from the Outputs tab.")

    with st.expander("Case results"):
        st.dataframe(results.round(2), width="stretch", hide_index=True)
        st.download_button("mc_cases.csv", results.to_csv(index=False).encode(),
                           file_name="mc_cases.csv", mime="text/csv", key="dl_mc")


# ----------------------------------------------------------------- export tab

def tab_export(cfg: ForecastConfig, res: dict, data: bytes | None = None) -> None:
    mc = st.session_state.get("mc_result")

    st.caption("Pick what to include and download a styled 16:9 deck. Charts are drawn "
               "at slide type sizes, gap tables go in as native editable PowerPoint "
               "tables, and every slide carries the basis in its footer.")
    opt = st.columns([1.4, 1.6, 3])
    basis_label = opt[0].radio("Deck basis", ["RMT Net", "RMT_OE"], horizontal=True,
                               key="exp_basis",
                               help="Every demand line, waterfall, gap and shortfall in the "
                                    "deck is measured against this basis.")
    plant = opt[1].toggle(f"Final IIC after plant efficiency ({cfg.plant_oe:.0%})",
                          value=False, key="exp_plant",
                          help="Adds Gap 4 · Plant efficiency to the gap slides.")
    opt[2].caption("Gap slides use the whole-forecast daily average (same as the WI "
                   "SYSTEM GAP tab); the other slides use the reporting year.")

    groups: dict[str, list] = {}
    for item in RPT.MENU:
        groups.setdefault(item.group, []).append(item)

    selected: list[str] = []
    columns = st.columns(len(groups))
    for col, (group, items) in zip(columns, groups.items()):
        with col:
            st.markdown(f"**{group}**")
            for item in items:
                disabled = item.needs_mc and mc is None
                checked = st.checkbox(
                    item.label, value=not disabled and item.default and not item.needs_mc,
                    key=f"exp_{item.key}", disabled=disabled,
                    help="Run the Monte Carlo first" if disabled else None)
                if checked and not disabled:
                    selected.append(item.key)

    if mc is None:
        st.info("Probabilistic slides unlock once a Monte Carlo run has "
                "finished on the previous tab.")

    st.divider()
    if not selected:
        st.warning("Nothing selected.")
        return

    st.write(f"**{len(selected)}** item(s) selected.")
    bcol = BASIS[basis_label]
    first, last = res["field"].DATE.min(), res["field"].DATE.max()
    if st.button("Build PowerPoint", type="primary"):
        context = {
            "cfg": cfg,
            "res": res,
            "mc": mc,
            "basis": bcol,
            "plant": plant,
            "chain_steps": _chain_steps,
            "level_waterfall": _level_waterfall,
            "wedges": lambda b: wedges_for(res, b),
            "wedge_steps": lambda b=bcol: _wedge_steps(res, cfg, b),
            "gap": lambda: gap_analysis(data, _cfg_key(cfg), basis_label,
                                        str(first.date()), str(last.date()), plant),
        }
        with st.spinner("Rendering slides…"):
            data = RPT.build_deck(selected, context)
        st.session_state["deck"] = data
        st.success(f"Deck ready — {len(data) / 1024:,.0f} KB")

    if st.session_state.get("deck"):
        st.download_button(
            "Download wi_forecast.pptx", st.session_state["deck"],
            file_name=f"wi_forecast_{cfg.report_year}_{basis_label.replace(' ', '_')}.pptx",
            mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
            type="primary")


def _wedge_steps(res: dict, cfg: ForecastConfig, basis: str = "TOTAL_RMT_OE") -> pd.DataFrame:
    """The wedges waterfall, shared by the page and the export."""
    w = wedges_for(res, basis)
    yr = w[w.DATE.dt.year == cfg.report_year]
    avg = yr[list(C.EVENT_CLASSES) + ["Future Options"]].mean()
    label = "RMT Net" if basis == "TOTAL_RMT" else "RMT_OE"
    rows = [{"step": c, "value": avg[c], "kind": "total" if c == "BASE" else "delta"}
            for c in C.EVENT_CLASSES]
    rows += [{"step": "Total agreed", "value": avg[list(C.EVENT_CLASSES)].sum(),
              "kind": "total"},
             {"step": "Future Options", "value": avg["Future Options"],
              "kind": "delta"},
             {"step": label, "value": yr[basis].mean(), "kind": "total"}]
    return pd.DataFrame(rows)


# ------------------------------------------------------------------------ main

def landing() -> None:
    """Shown until a workbook is loaded — nothing is computed before then."""
    st.title("💧 Water-injection forecast")
    st.markdown(
        "Load the input workbook from the sidebar to generate the profiles.")

    st.subheader("Expected sheets")
    st.dataframe(pd.DataFrame([
        ("INJ_RATES", "Base well state: RMT_TARG, WELL_CAP, DECLINE, CPS, Manifold"),
        ("INJ_EVENTS", "Dated interventions: NWD, RWO, PIC, Rigless"),
        ("FACILITIES", "Dated facility capacity (CAP) and OE, per FAC_NAME"),
        ("MAPPING_SHEET", "Well to CPS / Manifold / Reservoir / Location"),
        ("SETTINGS", "Optional: per-reservoir decline table"),
    ], columns=["Sheet", "Contents"]), width="stretch", hide_index=True)

    st.caption("Rates are in mbd. The app reproduces the deterministic AWPB "
               "profiles and the facility-constraint cascade: agreed target → "
               "manifold capacity → CPS capacity → plant efficiency.")


APP_CSS = """<style>
[data-testid="stMetric"]{background:#fff;border:1px solid #e3e8ef;border-left:4px solid #257de0;
 border-radius:10px;padding:10px 14px;box-shadow:0 1px 4px rgba(15,42,74,.06)}
[data-testid="stMetricLabel"] p{font-size:12px;color:#6b7280;text-transform:uppercase;letter-spacing:.03em}
[data-testid="stMetricValue"]{color:#0f2a4a;font-weight:700}
.stTabs [data-baseweb="tab-list"]{gap:6px}
.stTabs [data-baseweb="tab"]{background:#f3f6fa;border-radius:8px 8px 0 0;padding:8px 16px}
.stTabs [aria-selected="true"]{background:#0f2a4a!important;color:#fff!important}
.stTabs [aria-selected="true"] p{color:#fff!important}
</style>"""


def main() -> None:
    st.markdown(APP_CSS, unsafe_allow_html=True)
    data, cfg, page = sidebar()
    if data is None:
        landing()
        return

    res = run_forecast(data, _cfg_key(cfg))

    st.caption(f"{cfg.start_date:%d %b %Y} – {cfg.end_date:%d %b %Y} · "
               f"reporting {cfg.report_year} · rates in mbd")

    tab_in, tab_out, tab_prob, tab_exp, tab_gap = st.tabs(
        ["📥  INPUTS", "📤  OUTPUTS", "🎲  PROBABILISTIC",
         "📑  EXPORT", "🔎  WI SYSTEM GAP"])

    with tab_in:
        st.header("Inputs")
        st.caption("What the workbook contains, before any forecasting.")
        tab_inputs(res, cfg, data)

    with tab_out:
        st.header(page)

        unmapped = res["unmapped"]
        material = unmapped[unmapped.mean_agreed_mbd > 0]
        if len(material):
            st.warning(f"{len(material)} well(s) have no facility mapping and "
                       f"bypass the capacity cascade — "
                       f"{material.mean_agreed_mbd.sum():,.1f} mbd.")
            st.caption("These are the exact wells behind the warning, using the current forecast period and input workbook. No mapping is assigned automatically.")
            st.dataframe(material.reset_index(drop=True), width="stretch", hide_index=True)
            st.download_button(
                "Download unmapped well list (CSV)",
                material.to_csv(index=False).encode("utf-8-sig"),
                file_name="WI_Unmapped_Wells.csv", mime="text/csv",
                key="download_unmapped_wells")

        if page == "Total constrained":
            page_total(res, cfg)
        elif page == "Manifold profiles":
            page_level(res, cfg, "manifold")
        elif page == "CPS profiles":
            page_level(res, cfg, "cps")
        else:
            page_wedges(res, cfg)

        with st.expander("Download data"):
            for name in ["profile", "field", "manifold", "cps", "wedges", "spans"]:
                st.download_button(
                    f"{name}.csv", res[name].to_csv(index=False).encode(),
                    file_name=f"{name}.csv", mime="text/csv", key=f"dl_{name}")

    with tab_prob:
        st.header(f"Probabilistic forecast - {cfg.report_year}")
        tab_probabilistic(data, cfg, res)

    with tab_exp:
        st.header("Export to PowerPoint")
        tab_export(cfg, res, data)

    with tab_gap:
        tab_system_gap(data, cfg, res)


# ======================================================================
#  WI SYSTEM GAP — period-average capacity gap analysis
# ----------------------------------------------------------------------
#  Built straight from the cascade results the Outputs tab already uses,
#  so the numbers reconcile with Outputs by construction. The average is
#  a groupby over the daily manifold / CPS frames (vectorised, no per-day
#  loop), which takes well under a second for a full forecast horizon.
#
#  Daily averages divide by the number of forecast days, not by the days a
#  facility happens to carry wells, so a manifold that only comes alive
#  half-way through the period contributes half its rate - exactly as in
#  the field totals.
# ======================================================================

import html as _html

GAP_COLUMNS = ["TOTAL_RMT", "TOTAL_RMT_OE", "TOTAL_WELL_CAPACITY",
               "TOTAL_SUBSURFACE_AGREED", "TOTAL_IIC_TARGET"]


def _shortfall(cap: pd.Series, demand: pd.Series) -> np.ndarray:
    """min(capacity - demand, 0); zero where the facility has no capacity record."""
    return np.where(cap.notna(), np.minimum(cap - demand, 0.0), 0.0)


@st.cache_data(show_spinner="Averaging the gap over the forecast period…", max_entries=12)
def gap_analysis(data: bytes, key: str, basis_label: str,
                 start: str, end: str, plant: bool = False) -> dict:
    """Manifold-level gap table, CPS roll-up, field totals and daily trend."""
    res = run_forecast(data, key)
    basis = BASIS[basis_label]
    p_oe = _cfg_from_key(key).plant_oe if plant else 1.0
    begin, finish = pd.Timestamp(start), pd.Timestamp(end)
    inside = lambda df: df[(df.DATE >= begin) & (df.DATE <= finish)]

    field = inside(res["field"])
    n_days = max(field.DATE.nunique(), 1)
    man = inside(res["manifold"]).copy()
    cps = inside(res["cps"]).copy()
    fac = inside(res["facilities"])

    # ---- daily shortfalls, then period sums ---------------------------------
    man["MF_SF_AGREED"] = _shortfall(man["CAP-OE"], man["TOTAL_SUBSURFACE_AGREED"])
    man["MF_SF_BASIS"] = _shortfall(man["CAP-OE"], man[basis])
    cps["CPS_SF_AGREED"] = _shortfall(cps["CAP-OE_CPS"], cps["TOTAL_SUBSURFACE_AGREED"])
    cps["CPS_SF_BASIS"] = _shortfall(cps["CAP-OE_CPS"], cps[basis])

    m = (man.groupby(["CPS", "Manifold", "FAC_MANIFOLD"], dropna=False)
            [[*GAP_COLUMNS, "MF_SF_AGREED", "MF_SF_BASIS"]].sum() / n_days).reset_index()
    c = (cps.groupby("CPS", dropna=False)
            [["TOTAL_IIC_TARGET", "TOTAL_IIC_END", "CPS_SF_AGREED", "CPS_SF_BASIS"]]
            .sum() / n_days).reset_index()
    c = c.rename(columns={"TOTAL_IIC_TARGET": "CPS_IN", "TOTAL_IIC_END": "CPS_INJ"})

    # ---- average capacities straight from the daily facility profile --------
    cap_avg = fac.groupby(["LEVEL", "FAC_NAME"])["CAP-OE"].mean()
    lv = set(cap_avg.index.get_level_values(0))
    man_cap = cap_avg.xs("Manifold") if "Manifold" in lv else pd.Series(dtype=float)
    cps_cap = cap_avg.xs("CPS") if "CPS" in lv else pd.Series(dtype=float)
    m["MF_CAP"] = m["FAC_MANIFOLD"].map(man_cap)
    c["CPS_CAP"] = c["CPS"].map(cps_cap)

    m = m.merge(c, on="CPS", how="left")
    m["BASIS"] = m[basis]
    m["WELL_GAP"] = m["TOTAL_SUBSURFACE_AGREED"] - m["BASIS"]
    m["MAN_GAP"] = m["TOTAL_IIC_TARGET"] - m["TOTAL_SUBSURFACE_AGREED"]
    # PWRI and other stations last, CPS in numeric order.
    order = sorted(m.CPS.astype(str).unique(),
                   key=lambda x: (not x.startswith("CPS"), int("".join(ch for ch in x if ch.isdigit()) or 0), x))
    m["_o"] = m.CPS.astype(str).map({k: i for i, k in enumerate(order)})
    m = m.sort_values(["_o", "Manifold"]).drop(columns="_o").reset_index(drop=True)

    # ---- per-CPS roll-up and field totals -----------------------------------
    by_cps = (m.groupby("CPS", sort=False)
                .agg(BASIS=("BASIS", "sum"), AGREED=("TOTAL_SUBSURFACE_AGREED", "sum"),
                     MAN_INJ=("TOTAL_IIC_TARGET", "sum"), WELL_GAP=("WELL_GAP", "sum"),
                     MAN_GAP=("MAN_GAP", "sum"), CPS_INJ=("CPS_INJ", "first"),
                     CPS_CAP=("CPS_CAP", "first"), CPS_SF_AGREED=("CPS_SF_AGREED", "first"),
                     CPS_SF_BASIS=("CPS_SF_BASIS", "first"))
                .reset_index())
    by_cps["CPS_GAP"] = by_cps["CPS_INJ"] - by_cps["MAN_INJ"]
    by_cps["GAP1"] = -by_cps["WELL_GAP"]
    by_cps["GAP2"] = -by_cps["MAN_GAP"]
    by_cps["GAP3"] = -by_cps["CPS_GAP"]
    by_cps["FINAL"] = by_cps["CPS_INJ"] * p_oe
    by_cps["GAP4"] = by_cps["CPS_INJ"] - by_cps["FINAL"]
    m["FINAL"] = m["CPS_INJ"] * p_oe

    totals = {
        "RMT_NET": m["TOTAL_RMT"].sum(), "RMT_OE": m["TOTAL_RMT_OE"].sum(),
        "BASIS": m["BASIS"].sum(), "WELL_CAP": m["TOTAL_WELL_CAPACITY"].sum(),
        "AGREED": m["TOTAL_SUBSURFACE_AGREED"].sum(), "MF_CAP": m["MF_CAP"].sum(),
        "MAN_INJ": m["TOTAL_IIC_TARGET"].sum(), "CPS_CAP": by_cps["CPS_CAP"].sum(),
        "CPS_INJ": by_cps["CPS_INJ"].sum(), "WELL_GAP": m["WELL_GAP"].sum(),
        "MF_SF_AGREED": m["MF_SF_AGREED"].sum(), "MF_SF_BASIS": m["MF_SF_BASIS"].sum(),
        "CPS_SF_AGREED": by_cps["CPS_SF_AGREED"].sum(),
        "CPS_SF_BASIS": by_cps["CPS_SF_BASIS"].sum(),
        "MAN_GAP": m["MAN_GAP"].sum(), "CPS_GAP": by_cps["CPS_GAP"].sum(),
        "FINAL": by_cps["FINAL"].sum(), "PLANT_GAP": by_cps["FINAL"].sum() - by_cps["CPS_INJ"].sum(),
    }

    # ---- daily trend of the three gaps --------------------------------------
    trend = pd.DataFrame({
        "DATE": field.DATE,
        "Gap 1 · Well capacity": field[basis] - field.TOTAL_SUBSURFACE_AGREED,
        "Gap 2 · Manifold": field.TOTAL_SUBSURFACE_AGREED - field.TOTAL_IIC_TARGET,
        "Gap 3 · CPS": field.TOTAL_IIC_TARGET - field.TOTAL_IIC_END,
    })
    if plant:
        trend["Gap 4 · Plant efficiency"] = field.TOTAL_IIC_END * (1 - p_oe)

    # ---- well-level averages (for the connectivity map) ---------------------
    w_all = inside(res["well"])
    wells = w_all.groupby("WELL_NAME")[
        ["TOTAL_RMT", "TOTAL_RMT_OE", "TOTAL_WELL_CAPACITY", "TOTAL_SUBSURFACE_AGREED"]
    ].sum() / n_days
    wells["BASIS"] = wells[basis]
    wells["WELL_GAP"] = wells["TOTAL_SUBSURFACE_AGREED"] - wells["BASIS"]
    meta = w_all.drop_duplicates("WELL_NAME").set_index("WELL_NAME")[
        ["CPS", "Manifold", "FAC_MANIFOLD", "Reservoir"]]
    wells = wells.join(meta).reset_index()

    # ---- reservoir view (well-level, no facility allocation) ----------------
    w = inside(res["well"])
    reservoir = (w.groupby(w["Reservoir"].fillna("Unmapped"))
                  [["TOTAL_RMT", "TOTAL_RMT_OE", "TOTAL_WELL_CAPACITY",
                    "TOTAL_SUBSURFACE_AGREED"]].sum() / n_days).reset_index()
    reservoir["Well gap"] = reservoir["TOTAL_SUBSURFACE_AGREED"] - reservoir[basis]

    return {"table": m, "cps": by_cps, "totals": totals, "trend": trend,
            "reservoir": reservoir, "wells": wells, "n_days": n_days,
            "start": begin, "end": finish, "plant": plant, "plant_oe": p_oe}


# ------------------------------------------------------------------ HTML table

GAP_CSS = """<style>
.wig{font-family:Inter,'Segoe UI',Roboto,Arial,sans-serif;color:#1f2937;border-radius:12px;
 overflow:hidden;box-shadow:0 2px 10px rgba(15,42,74,.10);border:1px solid #dbe3ee;margin:6px 0 14px}
.wig .hdr{background:linear-gradient(90deg,#0f2a4a,#24466f);color:#fff;padding:16px 22px;
 display:flex;justify-content:space-between;align-items:center}
.wig .hdr h3{margin:0;font-size:21px;font-weight:700;color:#fff;padding:0}
.wig .hdr .sub{font-size:13px;opacity:.85;margin-top:2px}
.wig .chip{border:1px solid rgba(255,255,255,.45);border-radius:999px;padding:5px 13px;font-size:12px;
 background:rgba(255,255,255,.08)}
.wig .chip b{color:#fcd34d}
.wig .kpis{display:grid;grid-template-columns:repeat(6,1fr);gap:12px;padding:16px 22px;background:#f6f8fb}
.wig .kpi{background:#fff;border:1px solid #e3e8ef;border-left:4px solid #2b5aa8;border-radius:8px;padding:9px 14px}
.wig .kpi .l{font-size:11px;letter-spacing:.04em;color:#6b7280;text-transform:uppercase}
.wig .kpi .v{font-size:24px;font-weight:700;color:#0f2a4a;line-height:1.25}
.wig .kpi .s{font-size:11.5px;color:#6b7280}
.wig .kpi.red{border-left-color:#c0392b}.wig .kpi.red .v{color:#c0392b}
.wig .kpi.green{border-left-color:#1f9d55}
.wig .tw{overflow-x:auto}
.wig table{border-collapse:collapse;width:100%;min-width:1500px;font-size:13px;background:#fff}
.wig th,.wig td{padding:7px 10px;border-bottom:1px solid #edf0f4;text-align:right;white-space:nowrap}
.wig thead tr.g th{color:#fff;font-size:12px;letter-spacing:.08em;text-align:center;padding:9px;border:0}
.wig thead tr.c th{font-size:12px;font-weight:600;color:#1f2937;text-align:center;vertical-align:bottom;
 border-bottom:2px solid #c9d3e0;line-height:1.25}
.wig thead tr.c th small{display:block;font-weight:400;color:#6b7280;font-size:10.5px}
.wig .basis{background:#fff7d6!important}
.wig .bchip{display:inline-block;background:#e0a800;color:#fff;border-radius:6px;font-size:9.5px;
 padding:1px 6px;margin-top:2px;font-weight:700}
.wig td.cps{text-align:left;font-weight:700;background:#f3f6fa;border-left:4px solid #2b5aa8;
 border-right:1px solid #e3e8ef;color:#0f2a4a}
.wig td.man{text-align:left;font-weight:600;color:#334155}
.wig tr.first td{border-top:2px solid #c9d3e0}
.wig td.vsep,.wig th.vsep{border-left:2px solid #c9d3e0}
.wig td.fin{background:#eef8f1;color:#1f7a45;font-weight:700}
.wig td.cpsv{background:#f8fafc}
.wig td.zero{color:#a3acb9}
.wig .high{display:inline-block;background:#c0392b;color:#fff;border-radius:999px;font-size:10px;
 font-weight:700;padding:2px 9px;letter-spacing:.04em}
.wig tr.tot td{background:#0f2a4a;color:#fff;font-weight:700;font-size:13.5px;border:0;padding:10px}
.wig tr.tot td.vsep{border-left:2px solid #355a87}
.wig tbody tr:not(.tot):hover td{filter:brightness(.97)}
.wig .foot{padding:10px 22px;font-size:11.5px;color:#6b7280;background:#f6f8fb;border-top:1px solid #e3e8ef}
</style>"""

GROUPS = [("", "#1b2f4d"), ("RESERVOIR DEMAND", "#3f6fb6"), ("WELL", "#2f8481"),
          ("MANIFOLD", "#6b59a8"), ("CPS", "#2c4a8c"), ("FINAL", "#3a9a68"),
          ("CAPACITY GAP", "#b04a3a")]
SUB_BG = {"RESERVOIR DEMAND": "#eaf1fb", "WELL": "#e7f3f2", "MANIFOLD": "#efedf8",
          "CPS": "#e9eef8", "FINAL": "#e8f5ed", "CAPACITY GAP": "#fbeeea", "": "#eef1f5"}


def _num(v, zero_dim=True) -> tuple[str, str]:
    if v is None or (isinstance(v, float) and not np.isfinite(v)):
        return "–", "zero"
    if abs(v) < 0.05:
        return "0.0", ("zero" if zero_dim else "")
    return f"{v:,.1f}", ""


def _gap_cell(v: float, scale: float, extra: str = "", rowspan: int = 1) -> str:
    """Gap value with an in-cell data bar, coloured by severity."""
    txt, cls = _num(v)
    span = f' rowspan="{rowspan}"' if rowspan > 1 else ""
    if cls == "zero":
        return f'<td class="zero {extra}"{span}>{txt}</td>'
    mag = abs(v)
    if v > 0:
        colour = "#d7f0df"           # over-delivery against the basis
    elif mag >= 25:
        colour = "#eeb4ae"
    elif mag >= 10:
        colour = "#f4cf9c"
    else:
        colour = "#f8e7bd"
    pct = min(100.0, 100.0 * mag / max(scale, 1e-9))
    pct = max(pct, 6.0)
    style = (f"background:linear-gradient(to left,{colour} {pct:.0f}%,transparent {pct:.0f}%);"
             + ("font-weight:700;color:#7f1d1d;" if mag >= 25 else "color:#3f2d12;"))
    return f'<td class="{extra}" style="{style}"{span}>{txt}</td>'


def gap_table_html(g: dict, basis_label: str, title: str, subtitle: str,
                   threshold: float) -> str:
    t, tot = g["table"], g["totals"]
    bname = "RMT+OE" if basis_label == "RMT_OE" else "RMT Net"
    base = tot["BASIS"] or 1.0
    esc = _html.escape

    total_gap = tot["FINAL"] - tot["BASIS"]
    plant_txt = (f" · after plant OE {g['plant_oe']:.0%}" if g["plant"] else "")
    kpis = [
        ("", f"{bname} demand", tot["BASIS"], "mbd · Δ basis"),
        ("", "Agreed target", tot["AGREED"], f"{tot['AGREED'] / base:.1%} of {bname}"),
        ("green", "Final IIC" + (" (× plant OE)" if g["plant"] else ""), tot["FINAL"],
         f"{tot['FINAL'] / base:.1%} of {bname}"),
        ("red", "Total gap to IIC", -total_gap, f"{-total_gap / base:.1%} of {bname}"),
        ("", f"Well gap (Agreed − {bname})", tot["WELL_GAP"], "= Gap 1 in the gap bridge"),
        ("", f"CPS shortfall vs {bname}", tot["CPS_SF_BASIS"], "each CPS counted once"),
    ]
    out = [GAP_CSS, '<div class="wig"><div class="hdr"><div>',
           f'<h3>{esc(title)}</h3><div class="sub">{esc(subtitle)}</div></div>',
           f'<div class="chip">Δ measured vs <b>{bname}</b>{plant_txt}</div></div><div class="kpis">']
    for cls, label, value, sub in kpis:
        out.append(f'<div class="kpi {cls}"><div class="l">{esc(label)}</div>'
                   f'<div class="v">{value:,.1f}</div><div class="s">{esc(sub)}</div></div>')
    out.append('</div><div class="tw"><table><thead><tr class="g">')

    spans = [2, 2, 2, 2, 2, 1, 6]
    for (name, colour), n in zip(GROUPS, spans):
        label = name + (f" · Δ vs {bname}" if name == "CAPACITY GAP" else "")
        out.append(f'<th colspan="{n}" style="background:{colour}">{label}</th>')
    out.append('</tr><tr class="c">')

    net_basis = basis_label == "RMT Net"
    chip = '<span class="bchip">Δ basis</span>'
    heads = [
        ("", "CPS", ""), ("", "Manifold", ""),
        ("RESERVOIR DEMAND", "RMT Net", "<small>RMT_TARGET</small>" + (chip if net_basis else "")),
        ("RESERVOIR DEMAND", "RMT + OE", "<small>RMT_OE</small>" + ("" if net_basis else chip)),
        ("WELL", "Well<br>capacity", ""), ("WELL", "Agreed<br>target", ""),
        ("MANIFOLD", "Max manifold<br>capacity", ""), ("MANIFOLD", "Manifold<br>inj. rate", ""),
        ("CPS", "Max CPS<br>capacity", ""), ("CPS", "CPS<br>inj. rate", ""),
        ("FINAL", "IIC" + ("<small>× plant OE</small>" if g["plant"] else ""), ""),
        ("CAPACITY GAP", "High<br>gap", ""),
        ("CAPACITY GAP", f"Well gap<br>Agreed − {bname}", ""),
        ("CAPACITY GAP", "MF shortfall<br>to Agreed", ""),
        ("CAPACITY GAP", f"MF shortfall<br>to {bname}", ""),
        ("CAPACITY GAP", "CPS shortfall<br>to Agreed", ""),
        ("CAPACITY GAP", f"CPS shortfall<br>to {bname}", ""),
    ]
    first_of = {"RESERVOIR DEMAND", "WELL", "MANIFOLD", "CPS", "FINAL", "CAPACITY GAP"}
    seen = set()
    for i, (grp, label, small) in enumerate(heads):
        cls = []
        if grp in first_of and grp not in seen:
            cls.append("vsep"); seen.add(grp)
        bg = SUB_BG[grp]
        if (label == "RMT Net" and net_basis) or (label == "RMT + OE" and not net_basis):
            bg = "#fff7d6"
        out.append(f'<th class="{" ".join(cls)}" style="background:{bg}">{label}{small}</th>')
    out.append('</tr></thead><tbody>')

    scale_w = max(t["WELL_GAP"].clip(upper=0).abs().max(), 1)
    scale_mf = max(t["MF_SF_BASIS"].abs().max(), t["MF_SF_AGREED"].abs().max(), 1)
    scale_cps = max(t["CPS_SF_BASIS"].abs().max(), t["CPS_SF_AGREED"].abs().max(), 1)

    for cps_name, grp in t.groupby("CPS", sort=False):
        n = len(grp)
        for j, (_, r) in enumerate(grp.iterrows()):
            out.append('<tr class="first">' if j == 0 else "<tr>")
            if j == 0:
                out.append(f'<td class="cps" rowspan="{n}">{esc(str(cps_name))}</td>')
            man = str(r["Manifold"])
            out.append(f'<td class="man">{esc(man)}</td>')
            for col, extra in [("TOTAL_RMT", "vsep"), ("TOTAL_RMT_OE", "")]:
                is_b = (col == "TOTAL_RMT") == net_basis
                txt, cls = _num(r[col], zero_dim=False)
                out.append(f'<td class="{extra} {"basis" if is_b else ""}"'
                           f'{" style=font-weight:700" if is_b else ""}>{txt}</td>')
            for col, extra in [("TOTAL_WELL_CAPACITY", "vsep"), ("TOTAL_SUBSURFACE_AGREED", ""),
                               ("MF_CAP", "vsep"), ("TOTAL_IIC_TARGET", "")]:
                txt, cls = _num(r[col], zero_dim=False)
                out.append(f'<td class="{extra}">{txt}</td>')
            if j == 0:
                for col, extra in [("CPS_CAP", "vsep cpsv"), ("CPS_INJ", "cpsv"),
                                   ("FINAL", "vsep fin")]:
                    txt, _ = _num(r[col], zero_dim=False)
                    out.append(f'<td class="{extra}" rowspan="{n}" '
                               f'style="vertical-align:middle">{txt}</td>')
            sev = max(-r["WELL_GAP"], -r["MF_SF_AGREED"], -r["MF_SF_BASIS"], 0)
            badge = '<span class="high">HIGH</span>' if sev >= threshold else ""
            out.append(f'<td class="vsep" style="text-align:center">{badge}</td>')
            out.append(_gap_cell(r["WELL_GAP"], scale_w))
            out.append(_gap_cell(r["MF_SF_AGREED"], scale_mf))
            out.append(_gap_cell(r["MF_SF_BASIS"], scale_mf))
            if j == 0:
                out.append(_gap_cell(r["CPS_SF_AGREED"], scale_cps, rowspan=n))
                out.append(_gap_cell(r["CPS_SF_BASIS"], scale_cps, rowspan=n))
            out.append("</tr>")

    f = lambda v: f"{v:,.1f}"
    out.append('<tr class="tot"><td colspan="2" style="text-align:left">TOTAL</td>'
               f'<td class="vsep">{f(tot["RMT_NET"])}</td><td>{f(tot["RMT_OE"])}</td>'
               f'<td class="vsep">{f(tot["WELL_CAP"])}</td><td>{f(tot["AGREED"])}</td>'
               f'<td class="vsep">{f(tot["MF_CAP"])}</td><td>{f(tot["MAN_INJ"])}</td>'
               f'<td class="vsep">{f(tot["CPS_CAP"])}</td><td>{f(tot["CPS_INJ"])}</td>'
               f'<td class="vsep">{f(tot["FINAL"])}</td><td class="vsep"></td>'
               f'<td>{f(tot["WELL_GAP"])}</td><td>{f(tot["MF_SF_AGREED"])}</td>'
               f'<td>{f(tot["MF_SF_BASIS"])}</td><td>{f(tot["CPS_SF_AGREED"])}</td>'
               f'<td>{f(tot["CPS_SF_BASIS"])}</td></tr></tbody></table></div>')
    out.append(f'<div class="foot">Daily averages over {g["n_days"]} forecast days. '
               'Capacities are CAP × OE, the same limits the Outputs cascade uses. '
               f'Well gap = Agreed − {bname} (negative = short, green = above basis). '
               'MF/CPS shortfall = min(capacity − demand, 0) taken each day, then averaged; '
               'they overlap and must not be added to the well gap. '
               f'HIGH = any manifold gap of {threshold:g} mbd or more.'
               + (f' Final IIC = CPS injection × plant OE {g["plant_oe"]:.2f} (Gap 4 in the bridge).'
                  if g["plant"] else ' Final IIC = CPS injection, before plant efficiency.')
               + '</div></div>')
    return "".join(out)


# ------------------------------------------------------------------ exports

def excel_bytes(sheets: dict[str, pd.DataFrame]) -> bytes:
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="xlsxwriter") as writer:
        book = writer.book
        head = book.add_format({"bold": True, "bg_color": "#0F2A4A", "font_color": "white",
                                "text_wrap": True, "valign": "vcenter", "border": 1})
        num = book.add_format({"num_format": "#,##0.0"})
        for name, frame in sheets.items():
            sheet = name[:31]
            frame.to_excel(writer, sheet_name=sheet, index=False)
            ws = writer.sheets[sheet]
            ws.set_row(0, 34)
            for j, label in enumerate(frame.columns):
                ws.write(0, j, label, head)
                numeric = pd.api.types.is_numeric_dtype(frame[label])
                ws.set_column(j, j, 16 if numeric else 14, num if numeric else None)
                if numeric and ("gap" in str(label).lower() or "shortfall" in str(label).lower()):
                    ws.conditional_format(1, j, len(frame), j, {
                        "type": "data_bar", "bar_color": "#F4A28C", "bar_negative_color": "#F4A28C",
                        "bar_solid": True})
            ws.freeze_panes(1, 2)
            ws.autofilter(0, 0, len(frame), max(len(frame.columns) - 1, 0))
    return buffer.getvalue()


def flat_gap_table(g: dict, basis_label: str) -> pd.DataFrame:
    bname = "RMT+OE" if basis_label == "RMT_OE" else "RMT Net"
    t = g["table"].rename(columns={
        "TOTAL_RMT": "RMT Net", "TOTAL_RMT_OE": "RMT+OE", "TOTAL_WELL_CAPACITY": "Well capacity",
        "TOTAL_SUBSURFACE_AGREED": "Agreed target", "MF_CAP": "Max manifold capacity",
        "TOTAL_IIC_TARGET": "Manifold inj. rate", "CPS_CAP": "Max CPS capacity",
        "CPS_INJ": "CPS inj. rate", "FINAL": "Final IIC", "WELL_GAP": f"Well gap Agreed - {bname}",
        "MF_SF_AGREED": "MF shortfall to Agreed", "MF_SF_BASIS": f"MF shortfall to {bname}",
        "CPS_SF_AGREED": "CPS shortfall to Agreed", "CPS_SF_BASIS": f"CPS shortfall to {bname}",
        "MAN_GAP": "Gap 2 manifold (signed)"})
    keep = ["CPS", "Manifold", "RMT Net", "RMT+OE", "Well capacity", "Agreed target",
            "Max manifold capacity", "Manifold inj. rate", "Max CPS capacity",
            "CPS inj. rate", "Final IIC", f"Well gap Agreed - {bname}", "MF shortfall to Agreed",
            f"MF shortfall to {bname}", "CPS shortfall to Agreed", f"CPS shortfall to {bname}"]
    return t[keep]


WELL_COLS = ["RMT", "RMT_OE", "Well Cap", "Agreed", "Manifold Constrained",
             "CPS Constrained", "Final IIC"]


@st.cache_data(show_spinner="Preparing well average export…", max_entries=4)
def _well_export(data, key, start, end):
    """Well-by-well averages with manifold / CPS constraints allocated pro rata."""
    res = run_forecast(data, key)
    cfg = _cfg_from_key(key)
    begin, finish = pd.Timestamp(start), pd.Timestamp(end)
    w = res["well"].loc[lambda x: x.DATE.between(begin, finish)].copy()
    man = res["manifold"].loc[lambda x: x.DATE.between(begin, finish)]
    cps = res["cps"].loc[lambda x: x.DATE.between(begin, finish)]
    field = res["field"].loc[lambda x: x.DATE.between(begin, finish)]
    m = man[["DATE", "FAC_MANIFOLD", "TOTAL_SUBSURFACE_AGREED", "TOTAL_IIC_TARGET"]].rename(
        columns={"TOTAL_SUBSURFACE_AGREED": "_ma", "TOTAL_IIC_TARGET": "_mt"})
    w = w.merge(m, on=["DATE", "FAC_MANIFOLD"], how="left", validate="many_to_one")
    w["Manifold Constrained"] = np.where(
        w._ma.gt(0), w.TOTAL_SUBSURFACE_AGREED * w._mt / w._ma.replace(0, np.nan), 0.)
    c = cps[["DATE", "CPS", "TOTAL_IIC_TARGET", "TOTAL_IIC_END"]].rename(
        columns={"TOTAL_IIC_TARGET": "_ct", "TOTAL_IIC_END": "_ce"})
    w = w.merge(c, on=["DATE", "CPS"], how="left", validate="many_to_one")
    w["CPS Constrained"] = np.where(
        w._ct.gt(0), w["Manifold Constrained"] * w._ce / w._ct.replace(0, np.nan), 0.)
    w["Final IIC"] = w["CPS Constrained"] * cfg.plant_oe
    w = w.rename(columns={"TOTAL_RMT": "RMT", "TOTAL_RMT_OE": "RMT_OE",
                          "TOTAL_WELL_CAPACITY": "Well Cap", "TOTAL_SUBSURFACE_AGREED": "Agreed"})
    out = (w.groupby(["WELL_NAME", "Reservoir", "CPS", "Manifold"], dropna=False,
                     as_index=False)[WELL_COLS].sum())
    out[WELL_COLS] /= max(field.DATE.nunique(), 1)
    expected = [field[x].mean() for x in ["TOTAL_RMT", "TOTAL_RMT_OE", "TOTAL_WELL_CAPACITY",
                                          "TOTAL_SUBSURFACE_AGREED", "TOTAL_IIC_TARGET",
                                          "TOTAL_IIC_END", "AWPB_INJECTION"]]
    check = pd.DataFrame({"Metric": WELL_COLS, "Forecast total (mbd)": expected,
                          "Sum of wells (mbd)": out[WELL_COLS].sum().values})
    check["Difference (mbd)"] = check["Sum of wells (mbd)"] - check["Forecast total (mbd)"]
    return out, check


# ------------------------------------------------------------------ the tab

def _gap_report(data: bytes, cfg: ForecastConfig, basis_label: str, start, end,
                title: str, threshold: float, key: str, plant: bool = False) -> None:
    g = gap_analysis(data, _cfg_key(cfg), basis_label, str(start), str(end), plant)
    tot = g["totals"]
    bname = "RMT+OE" if basis_label == "RMT_OE" else "RMT Net"
    sub = (f"Well → Manifold → CPS · daily average {g['start']:%d %b %Y} – "
           f"{g['end']:%d %b %Y} ({g['n_days']} days) · all rates in mbd"
           if g["n_days"] > 1 else "Well → Manifold → CPS · all rates in mbd")
    markup = gap_table_html(g, basis_label, title, sub, threshold)
    st.markdown(markup, unsafe_allow_html=True)

    # ---------------------------------------------------------- gap bridge
    st.markdown(f"### All IIC gap bridge — vs {bname}")
    gap1, gap2, gap3 = -tot["WELL_GAP"], -tot["MAN_GAP"], -tot["CPS_GAP"]
    gap4 = -tot["PLANT_GAP"]
    total_gap = gap1 + gap2 + gap3 + gap4
    base = tot["BASIS"] or 1.0
    names = ["Gap 1 · Well capacity", "Gap 2 · Manifold", "Gap 3 · CPS"]
    vals = [gap1, gap2, gap3]
    if plant:
        names.append("Gap 4 · Plant efficiency"); vals.append(gap4)
    mc = st.columns(len(names) + 1)
    for col, name, v in zip(mc, [*names, "Total gap"], [*vals, total_gap]):
        col.metric(name, f"{v:,.1f} mbd", f"{v / base:.1%} of {bname}",
                   delta_color="inverse")

    S = charts.STAGE
    steps = [
        {"step": f"{bname}<br>demand", "value": tot["BASIS"], "kind": "total",
         "color": S["RMT_NET"] if basis_label == "RMT Net" else S["RMT_OE"]},
        {"step": "<b>Gap 1</b><br>Well capacity", "value": -gap1, "kind": "delta", "color": S["WELL_LOSS"]},
        {"step": "<b>Gap 2</b><br>Manifold", "value": -gap2, "kind": "delta", "color": S["MAN_LOSS"]},
        {"step": "<b>Gap 3</b><br>CPS", "value": -gap3, "kind": "delta", "color": S["CPS_LOSS"]},
    ]
    if plant:
        steps.append({"step": "<b>Gap 4</b><br>Plant eff.", "value": -gap4, "kind": "delta",
                      "color": S["PLANT_LOSS"]})
    steps.append({"step": "Final<br>IIC" + (" × OE" if plant else ""), "value": tot["FINAL"],
                  "kind": "total", "color": S["FINAL"]})
    extra = ({"catch_up": tot["RMT_OE"] - tot["RMT_NET"]} if basis_label == "RMT Net"
             else {"split_first": (tot["RMT_NET"], tot["RMT_OE"] - tot["RMT_NET"])})
    left, right = st.columns([1.1, 1])
    with left:
        fig = charts.flying_bricks(steps, f"Gap bridge: from {bname} demand to final IIC",
                                   zoom=True, height=500, **extra)
        share = gap1 / total_gap if total_gap else 0
        fig.add_annotation(xref="paper", yref="paper", x=0.99, y=0.97, xanchor="right",
                           yanchor="top", align="left", showarrow=False,
                           bgcolor="#f3f6fa", bordercolor="#c9d3e0", borderwidth=1, borderpad=6,
                           text=(f"<b>Total gap {total_gap:,.1f} mbd ({total_gap / base:.1%} of "
                                 f"{bname})</b><br>Gap 1 is {share:.0%} of it"),
                           font=dict(size=11, color="#0f2a4a"))
        plot(fig, key=f"{key}_bridge")
    with right:
        plot(charts.gap_by_facility(g["cps"], "CPS", "Where is the gap? — by CPS (mbd)", bname),
             key=f"{key}_where")

    if g["n_days"] > 1:
        trend = g["trend"]
        tf = charts.go.Figure()
        for col, colour in zip(trend.columns[1:], [S["WELL_LOSS"], S["MAN_LOSS"], S["CPS_LOSS"],
                                                   S["PLANT_LOSS"]]):
            tf.add_trace(charts.go.Scatter(
                x=trend.DATE, y=trend[col], name=col, stackgroup="g", mode="lines",
                line=dict(width=0.8, color="white"), fillcolor=charts._translucent(colour, 0.85),
                hovertemplate="%{y:,.1f} mbd<extra>" + col + "</extra>"))
        charts._layout(tf, f"Daily gap vs {bname} through the period", height=380)
        plot(tf, key=f"{key}_trend")

    c1, c2 = st.columns(2)
    with c1:
        cap = g["cps"].rename(columns={"CPS_CAP": "CAP", "CPS_INJ": "USED"})
        plot(charts.capacity_use(cap, "CPS", "CPS capacity use — IIC vs capacity"),
             key=f"{key}_cap")
    with c2:
        st.markdown(f"**By reservoir — well gap vs {bname}**")
        r = g["reservoir"].rename(columns={
            "TOTAL_RMT": "RMT Net", "TOTAL_RMT_OE": "RMT+OE",
            "TOTAL_WELL_CAPACITY": "Well capacity", "TOTAL_SUBSURFACE_AGREED": "Agreed"})
        st.dataframe(r.style.format(precision=1)
                       .background_gradient(subset=["Well gap"], cmap="OrRd_r"),
                     width="stretch", hide_index=True)
        st.caption("Facility capacity is shared between reservoirs, so only the well gap "
                   "is split by reservoir.")

    flat = flat_gap_table(g, basis_label)
    d1, d2, d3 = st.columns(3)
    d1.download_button("⬇ Gap table (Excel)", excel_bytes({
        "Gap table mbd": flat, "Gap by CPS mbd": g["cps"],
        "Reservoir mbd": g["reservoir"], "Daily gap trend mbd": g["trend"]}),
        file_name=f"WI_Gap_{basis_label.replace(' ', '_')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        key=f"{key}_xlsx", width="stretch")
    d2.download_button("⬇ Gap table (CSV)", flat.to_csv(index=False).encode("utf-8-sig"),
                       file_name="WI_Gap_Table.csv", mime="text/csv", key=f"{key}_csv",
                       width="stretch")
    d3.download_button("⬇ Styled gap table (HTML)",
                       ("<html><head><meta charset='utf-8'></head><body style='margin:20px'>"
                        + markup + "</body></html>").encode(),
                       file_name="WI_Gap_Table.html", mime="text/html", key=f"{key}_html",
                       width="stretch")


def tab_system_gap(data: bytes, cfg: ForecastConfig, res: dict) -> None:
    st.header("Water Injection — System Gap Analysis")
    field = res["field"]
    first, last = field.DATE.min(), field.DATE.max()

    top = st.columns([1.3, 1.25, 0.9, 2.3])
    with top[0]:
        basis_label = st.radio("Gap measured against", list(BASIS), horizontal=True,
                               key="gap_basis_radio",
                               format_func=lambda b: "RMT_OE" if b == "RMT_OE" else "RMT Net",
                               help="RMT Net = what the reservoir needs. RMT_OE = Net plus "
                                    "the OE catch-up. Changes the demand basis, the well gap "
                                    "and the shortfall-to-basis columns.")
    plant = top[1].toggle(f"Apply plant efficiency ({cfg.plant_oe:.0%}) to Final IIC",
                          value=False, key="gap_plant",
                          help="Off: Final IIC = CPS injection. On: Final IIC = CPS "
                               "injection × plant OE, and the bridge gets Gap 4.")
    threshold = top[2].number_input("HIGH gap flag, mbd", 1.0, 200.0, 10.0, 1.0,
                                    key="gap_thr")
    top[3].caption(f"Period: the whole forecast, **{first:%d %b %Y} – {last:%d %b %Y}** "
                   f"({field.DATE.nunique()} days). The table is the daily average of the "
                   "same cascade the Outputs tab uses, so it reconciles with it exactly.")

    period, single = st.tabs(["📅  Forecast-period average", "📍  Single date"])
    with period:
        _gap_report(data, cfg, basis_label, first.date(), last.date(),
                    "Capacity Gap Analysis · forecast-period average", threshold, "gp", plant)

        with st.expander("Well-by-well period average export"):
            detail, check = _well_export(data, _cfg_key(cfg), str(first.date()), str(last.date()))
            st.dataframe(check.style.format(precision=3), hide_index=True, width="stretch")
            if check["Difference (mbd)"].abs().max() < 1e-6:
                st.download_button("⬇ Well-by-well average (Excel)",
                                   excel_bytes({"Well averages mbd": detail,
                                                "Reconciliation mbd": check}),
                                   file_name=f"WI_Well_Average_{first:%Y%m%d}_{last:%Y%m%d}.xlsx",
                                   mime="application/vnd.openxmlformats-officedocument."
                                        "spreadsheetml.sheet", key="gp_wells")
            else:
                st.error("Well totals do not reconcile with the forecast; export disabled.")

    with single:
        day = st.date_input("Analysis date", last.date(), min_value=first.date(),
                            max_value=last.date(), key="gap_day")
        _gap_report(data, cfg, basis_label, day, day,
                    f"Capacity Gap Analysis · {day}", threshold, "gd", plant)


main()
