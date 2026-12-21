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
    'c-qB%>v9`8vgUt2MQwHTY1XJjlhnnMrs)W^t?uzTzJ=|cjtMS<E|NvDj(HmvX^E}z-}3<bGW&lYWuIif%mh$CT}aB)bJjC$lf^;;NF?%(gzx+Bri=A->kT%^bQG^rZ@gG}>q+eW_L4rv!zf*Q%jh;v8@1ZodF%~V$?aqvdS9YxGK$vm$Q$DC+r=swMpL{wjo0hgs}H7|IP?~)Xnu=-qrY#W(A&n->EbT*W&k%|M`7)D6~}XcN)~7pdaHO8cuDGQQb3Kr#H;PyBwnF;y6_?|jaNyWdY|KXnR>}O^@fY-VzcrVb9uK$qilHB-f)wy7c);yY#q;*Q;ZP9TrmKe+<LoQ+^(YKWE*<7t7POw^N}}M0F0Nex6`;$d-Kzk_hG$?quDfBdozIaMyu$KTBoshm#in=r%(7Yi#u-?^Z3&z%oU^Z2nGP^epKg;n(zCy@e0H0_s5&{W)=7QUNT!QR%`S<U#z2bvY4l}ntC>i))Vt(zL_nzUX*(CrGB);fbjtTUyjT(o^XTb)n5$$Gajz_joU@;jby<MlZA{(Jxw<Q`jmQR2%qD=epsu$eDfb($Me5yjoX(ePks8{Z}XG$!PE9d)35#V{^bjP5Xa-z_{^`px&G_l_(5~rj!q-L_Ve2}AL+r%`8r;O-VYx@H?jBY%O67T{bI0KFGBAx@$^f)1}%l&^(u*`So~<79@FBF{o1?hS2rI&-T+3||E_)ZbQCxJ5FLz9pSDlrW3xH9xIC4o?dZITr!_D8L!)~-j)v;pi>URKKb}XY!??{K<KgM~=~KT~s{us~y@YAkzf1fcy1rdBrqOn>SvNka-|F(cGfIZ*I`=kS%+=R%G)t!24ow|%Nq&zzt#-(?yXpXkfsAe$E#p;xa4XOKyGgQ+F&M&q@hN}3i?$tw4gs-F*3($^X?m9qpXv^2MFQ33eRQ9s@)m6Yd4bk2^rp!?R(*aqYK_iD1N8cPyjsu?ou8v=N_%>PT^6lwlX>Uk3Y*==vW#c=IqmqsON#vf0Q8^$l^#yxdFND(YFj<3`~a*`u5JfWy&3ZV0{^hFfxBUsb^Nf=9Q&$wW&zV^5Km<Y1=J4~D{#sDEb`#J$B}^Qd>Vr-j&dF6XO>^umTo=3bfaab*=S#cwIFb5w=s&x(Pp})%_rNv&oep#N!M!MfzyF^Du$YR$IQFZXcl|PoIgikgx+uxt-z(}JA?ohm$@c=MaSMc8W7+7@bUT=+Mf?RDF6NIkNr0{AN?!O+OPcQJFt7~>Mx6A<&EMQK!x5sUT4kT-f%0kF?BP%<Q<XF8BUHjOL_nK^~dLb>HqqUTj&igKVARw{^sTd|Daie{P6nv&C8$PzLK9DR^dN?_n`#R&oAFxzfypNZ^-lCZeG3Wzk2&Y+Gti}I<bDrcar_2c#it%-K*<2AG04XPotB;g=u&F?)v%5kAHL9eXZ4=zkT)g{f7+qAK!kwe$@vm@g^@z*DOab%)KJmw%)>b_a&aC)3-Y;dF#WkKYjT1{m<9WZ~6xD3aa|<LVfx2dH>_}`(JLXL7IgrzIyY<0!XW*U%CG6-B10OZ~pz}`Nx-U-(>H|n)Nc&9orK%)3ILI{VSUHg*vKU`sw<^O$mD5{Px1x1d7gods{*@?_NGHq1X4x?KDnPXHzJ`WQD?eyJQ_g=;ADX8V`gnUS0om^QwX_Xsx|B@!BsZ2>y8u&VoHxe|rO6X_1n0wpj-LZtD0Ax*j&^G8!i9?S2~ZuSpjidG$MPhiR-=5%~Kk*N;Ol{_AL-j2F|9-N3IP8X}jn_X?ClPyX#Ea6VF?fKWeAJXW{4`8fn49cFLP4!!<(^UK@!FP~q(!g6S3=7^M;rx!0ye!gJ+<MRBx_0w~$pqyWv@yF}ti_2Dvw2~T_xz`t!qdrb<uSg^LIl0}Cs?1uz6|`9BS1e2UGx7cR5CqV@2cw+4n#82gUtz)|9!}4ifp`2Y19>G=^Zkzm*^34ck<i8`Q22j`EP~E2a*Jdmlw$dvgaXMK790)IeOV$Vw~ft`j0QdWS|*T<^0JQa*PXHd<KWo?KmGdSlfg5f;J(wuU(tLxA-On>#~@m73xRj}v{V3Z^{eZ}Qp<OvVf3X#{v3)bq#ltrABrL{Ta4n4fA4Lu+(~TXP3aaq-f8Fj6t+vJh2gC`m*+r4=d>Aw3b7seCu?hqc_5K2AtJMmKcV^PK?9jkVR(kEMzhV+SCa_%?^TRVKPQ|jide1|<75idg1XcCXnY0Jpz$JFM?bG1$wOs7T|sS1*Im#=&moo)48p*e#G@;3y;)A<E>l#a(I5@D9+bV0-ltXXSJ2dp2#S%nBJ+%g-SD2P4WrFH5Re+kpS@4g!zcY4aiwTppfOR=rKftJ)bSN*H>A!eG??)xWBvsu82t*gIWq&pSSRyMT+1G?(b@4t+BPtTI-WIFF*L1VT=#kRW5a^v^bYSfdqLJ;+GlO5qX#6Ds%2QbZA7C{A8ZQXFp&>Xbzm;lopIfFM&qvk0{jGm2Q-3j0EdrrtaV2?z8)K^ni!3cGvhhO0$8hNf)uS&CK<xa9jzywcH@+=qz4{D`S#l7I<F8-$EUx2jaou0ub?#bQ)uxcKSx4@1=^~l<Zt~#f4nOT4P>;0s(Cuy46&8!dg#qY>moP+3~zL;CwKhsAGTLvqc#5eBe>8idgg;Wmthl+{U4vGcQS~9vo|dst@c__BW?Tm+y7(|Y)$%jGMBy2A9<c78-Ea`N(}7W@va;=Yd3f9+59-jqae7)I!~b`pxgO~oJQ2_CK^uo0n8tG7zXkB4xS%xeYaph@o=+FAU0AmLsItl&}-`ntPD_VN<N-wz6BX=YqE#DyGgXh3-~Klwo8h!^Hgcrk*E`ixM5hS0G`0oK_j95_4rv$n7I<?^s4z{zfR*`&>%*OJB)h4Z;G10%!k2z;?6%&pGJ%F>Po)~$US5$R}GC${uh!nW+Cn9Uqrq#qmKQPul7;)KpB8|vrqe<rM=SY_P|g*i9-PGGOkj=O>2kosQb>nVoP}iOY^9rnpMG|^2{lx*&8Nx4i@Kfk+8OhS>!>%cy3#KX%BD6O~9~&Kw*hD0J*9Rz<M4TVO~$ggLl(tzCMn}<75csV7TSogdfykE!(hXjkR6`RM411(Mb(uXF!cDS_LwLP^H6%mR?-agE555dMJa&M2i&_OTs|(>R(dtA*1!LLDolRi0e*zM*73?OfJXGa!LQpnK3F^4(7#6b+umxXJpOrdO4c4XjQ1P8C1#1ya-C><3-0$KPO9oNhgatr6#hkD+nH~9_VrMgbx{~>`F#VsbHRiy0?C~U+$ir<t8ouc&PnRr*1|BCzHWq&{!|}?BvcXmW3Ud!77Mp=6tqT*85N?e|o(Y#|T*|k!ceNba!ke$Kl|$8qo2T784fj%6&Vi=;g>mEH!Hn+%|b<i`Q<nZP?1r7MtDysy1BSQ?y%v<UK~-iM4>H*RgN!Smo|>I%feG=D{7@xA?Rek5>1i1u>wyf0#Jc5|ed1uf8IV1O6KadZ4|lZ{CHXo4b3kV!!Ry#Vyk9&|kr$wb{yTQq)#+Caf?aSksVc<LM$=({Ao6vf%~n^%}G2z8=WmLEh+xwGGRZLxP<yS<3+RCoEd?9LV9vf+3OLexdz6x3_)w-w(X+|E3sbx=cRDsrdUn{-WLVm&52J8dtdK<yE6<c3P^jGGv&9_<@Wq8j=gFI5vem+qh@q;CKPt_!Oc{X&YBq@8jt<ncw!sv0hKt2y!Y@onX1Py7woFl`8VQlC|*u!Nv`irfB2HAJc+&p>YdQJc)ei{mt@VQ0Wpu(f&ADk<KmVKDP`7KyN>U-xrG+)b$0-!;YuoIXOqvMYF6SWCzKc{$gA{T5{H`&E&}2Rbj^b#Bprz4vV)MN2FpPyo(i~h-iF|3Bn7Z;vC9|QHw(BkxB%Zo^T|bNbYk2Gok*&8nN8z5C8aK6i?UD4*?qw3--)LQ;GRJ;Q*5u02%73d$>EasXSQRTfQ_#wa1{1NkP*R&K3wPXI1KRil}Sw0d`2FgVH*5f}rDyoE{XOvwA@wN#MyE!Ms|nr6GCAy#J(7IL5!=SUBrdsX~+(O3^k|))IF{K_l1LnPM-{vNsz|(UaNLl`=m_wUnl>U{I;>Nmiq=3Ecm**%SA%1b8E(4Py1yH)im%so;z0`n+NyUihKB07jH~i&FL#@roNN{9+hiYG4GmBMFa*3Mfhp;^XD=U4POPA?`^M+Bg6K;r}_WlX5bp>~-*&Z2Y2Z4xCnmFB&1cPQNI|Prg&<EgB}-sO0d{7~zG}h`cK7ItF|skXO&@4_~||+1riQ_t3#j8^UDSlxZ@^Du_q*I?r9B;K=(DxYJP2JCDPOrTfzqzj!}-O-D`88qrRi9c4(v$m)8+(IBmV35v5;8imlGXc2w}U(t0Vg2Fo=)u)T#&rIU_!6d;0MeX{Te5DtO`1MozlELK-p?^}?V3tCXs_WCDVwy^-lTptNWb4Up?Rc|fUhl3Y*(VfY|2<jOWd|}@1XTpx^NxyqxjSH30}Gbf)>Yt`L*g^q84u|MOj(T(Dg+IO)}c!uh)$0TN8?r2Uj+Bvo>n=gi^a-fFnE)AnI!qB4xV|<j7(Fc)8Kvm+p)q^rtT?#G$!7$l%CVzryys+=`p%HIfFh!z=&4bcr(Cv{<pTnIW2OJSsYIqpa!8C%%5l)&32&iyDs3DkP`?qBq7o#iqyacp$xtf{en7vr&f}}uyaYRJ}1;6kGwEWGp6E5CwiDrX(y9CW1Q5AgX4DA00pX6C9Hv#yRCkTN?cY71dX_3jU6GM&(P$u6d#*0X*E3!3;MfcaJ0_C({}juG-UhO*Xn#LZz?ZVbL5Xjqhynslo-vYI!YkYKg$IisT?)3@@w!spB_?@YQ+6alO+@qO0`kSSKj5IN7!tfTfTnFl%Fpf!+y7$Ny41i?DZ-gY2dZrKio5$CH`t#_1NShxIALOq|33bBBn~gWFdOVlpaw(Se~0tEbe#6WYLl~Bvvv&)n=YUFhVrld-TCEnC@`XQ*_e>+@6ENB7z+_Hg#1yDovV8uhh}v=*eu4st_fVza{YggiP^#MibM?#STan{#Sb}ikKT`!A^U0%r>@GKWXW)@=E4<546}{OIA9+7+Ja`x#NI*!o5lg+7REBogg7(qw5|~SDAF*>6W9VLbB-MPH%-m(v{v-uq{Wer>BKzR_>3R&DB0T3-y19UI!+vY#EI@?E@z)BI$_re6U@`<eyXr<}x-i)~*g-0kjvqC^Oog_%2Y@I1$Ryd-OX5P1c+yyqF_jZ@pM$@gK1o;?b>EPjZ$4ag;={_ZSYsm?FhWkH0!@^@6LKt2K7K)Ya}wHor&{t$k+i7x2!zrjAr$<+Pz3gk~o}BS?Bo_r9gRoL^!^njNLrZd>Y81@`V?h$E|jLi_w_>z4=(lRaeiRy*`EmxRRtjRlz{I5dF=r7`WC6tcV5GO1%TBl&>YY@0k40LzrFswowRKZsiwXCpKGZ15BquG}oU!!$1UYe77E@Vbz9h0Rfa&(5LwxYK#ecCon@_zKvG#=FD5{!reckofJq<swi>0i784k2e0uT~hRDPG~Lb+m3lX+`qauaqe8-Y(4snTGu5N+P`NC4tWXLSK}W5Hjm9_5u0l3fZ0-JN~ZHG7E1bd>-=AnuVlv-o#db$2}Mtvlu&d|5t?ch!pfSKk&RWlmyo5e+^d}~PckzujtC8QMDE@OM1IyC>SPdFNylgWMSP@^M7_;uPlT0Ya+PgSW`~>!Z<wS0c29m;PK9b&NZm~qZWfqHsCtZ$(`%bNW8atZg~93gz*D-S-0^JhCwumOC2{guiYm{r@la~7u$$eH`GqSSov-5C2vKCyg#4=naHw2jPgwpvAvqanubp_Kk3~Mqi5Ts@(@Ek;Cza6b3xuk(d|1m56RIpwq;w&#i$YoDujNrj@vj`zEP5>Au~L}UO9hY=q;o-LA#WAK%R#e#FF@lEy?0|m^jRxAI{#JH6OjqhOK9yV&dKXfq8BQkjw67zu!GZ9dRDH|Ltrd*hj^Dz65w`L+Uuj7(eyxRHR6}12cif${z}u1`jUh;*LOGSDnDD#WW04vqn_pT%L7wXvIClWV;8tRzElTXN#ro0maY>}WqKGebcjbe(njv~bHXurEgur2JXy6t!2$b&Z67--feE=S$-w#?Z};b4d2SMqYH(;c<1bl0F1XYX@hd)+0iK+aC*0GcBb^DMU+{i5bya9%G=?P{BU|MYhWZJqyPMSe<@#Og3I1x+UnhKGjAindm@`u7K%ni_XNnv*h6{?~*VOuOkd@bG)b08Nkz&vURQ-E`b;rrGS)JuhE66}K$X(oLDo$0vJBzwir+5}~JG%9(V_>A^{h$Bs<+9VO6G*E6)U#;-YMY?yxc#22mmTm<G`tgnCz+(h6dfxN4g92xU5YSUX%vreVZi0p#j5v6$Pzd^GVSFPl=nC-bg;UhGHP!_rKf-;Z5N3GDsaKRb>(+|CZ5+8d0t@}o<m2=Xsbal>4>v-!k1+ygFe0xJ<uF`#m+N@QzBv*tbCv!wGuH)Mx$x$7h7kdz0AGRYVD5GvqNla9Ab8u{>p=^>@b(uVTlR$a_`!d<RWC>_6pfS_7=6W;3Zm*5h(8?Enq(Qlp#J_v!3hN%up}*)#`qUQ?igNRok@+bllOLxC?^dU#`^~6?he6Wx*<aBQS_SPtMW!l;{^n9wBkCkgYR2N36^YIJL}xR<lZ17p0$AM=n3ktBZOX*he@^4@Gj!SG}Q)rr}_87Pkt=Cl0m{4m|Zh4v1D;Vb?vlQIQ3r>=}w<HA9__vX7iO^(;ru4FVAaoQTre!=(@Grfk<}2F2Z+(ZcsC^nERs`ZxxEpe|9B;;_NV0uJcIYS0RRf$!mfZH)8r;1r(&$!8cRl%!xXS``Cq<V3tJm@yid?J3+eBj`&iTXC0^E)z#COX5R#y`tz*X~WOmGgqa5ih?OS5m%D?7-XLMr#qnTX4(d=8NY_Qb|{-JLBp>fB!RC24=>Fs)sbEpJPsYMI&97V<YEULBcsX9KD=r)zZWq*)MA%;{RSMs#N)DQ=!Fe>dwM7l#NQxcAF*;7y&t-CuK4(;rAFQa$hlEm5z;0R(sV?~X?2?MKEDzP6zBMxUpydar)KPA;&M=}=y9Q=YbDI?pE?M`hhct!8NNpOkoZnmC*1Bx_(_LIpxR6kC_p5>;4fk7fxUK^L8gv5>MS>a`j{Y@Vjazp_+@`PAm@!v&u*5w>wMlCb5;EtY`qWUYx0QB%9n$5qrR|ql}4vBAL%)#gSfv`$OtaQL1-iTXMA3HG%R>HVm2J<>`W*_k4K@%3Dg4E%r>IoP$?41W@CU*%#&!gpp-XpB=L&yEJ7(FkfKTqrMGRRK8hSImQ1_(EgkexbFEJnR4fMPd}14t_P~uXYJRL1h$Ft>sO;LF095d2HK2%&5mAQ!%9OUjw35Zhf(qAOG~~%x*>DQ7hC>KRH6CdE<TH9=6){klnZ!u6TQTbRWggk@@n99PD@cPQuQp@u%EqO_#{dl}IdL%$jWs{mYMWNo+u6GIH^;(3?+viI^)|B*)s`!q;n9_PI^NA+Z{V|1)dS?r9`6u#yr>^vUBmJeHvj(S!_E7@zJ2*#HPH@)j_Tj`0F1>WL%Hwl1;CCG8x<=sth+yl9x@*g9qhoXL#cay(4ctGJgPT!VjeZnC(TRYNivjqB`CtwaP%a5a_Gr?)qVQE&S&Hqg2SbO5=e-b)k)FPNt;~oNYWCA;(8#Fr*X<Mk<XfPj<f-;a$l_WM<y+<@Ge3U^elThFunIpGTg)PO7|)U6hqHCWZq4@?^#Y*&w^YATxK07N^oaRN2~9zLN${<1OTN<$>!*`*wdyrp%qyYTA>A_BNQqxT!G+CYyoNR2LgrV{YL^r%DSP2{_SeXbU>KX-1VR(bpN1t-I}+n`NAiHLDAFAY@TKreiE#Xn0ph^(d&b)BD^=(uWzWw+uJ(3*gADJdYB0qJ`tsC^G-dZembJDnfZqt7t*q1iS~>DwB?SVp)`mct^4qs#v0u$SD;q1!`>1qSExE5%|g!_c!_rAe-y3+_6l55J9T=*bX?YmU2LSPato`2uS}>)+=UgRkg>zCpdH3m1ufEN@dZoovK%DZn0i0+hEtQ3eFo(8IkAE$gqAB?DZ*QzyH;f77&bwJkqGueN%;CO0|6njW1^EUOoAZqW&Ht_7!tjcZrz<^h7x=YZ0g}r+5IwfWcZtz*ydGNMEsxdr01^nXth|fRj-H>_08bOV{dP|?%#$=EOFT8Yba^QqIXzP2X>e8h@e@oSmOaAoTKv2Hdz6mOYeVlR3}&YJY#uW9&a}81Y&_mp~#h_;K6Fwe4RVObaI)(+_t51MU0Lropxk&ncD&g>8=`v#ApGxwNgmTS+>5C3^rBrG7}^j$GoqCJ6k)w)2W-rahr}fMdWM=^5Nr=I5E^&6|zmJcwRpx3lhuRBt5#45ddOe<u~FK4Pw=_oEN9eL)D0$dF?Zm6U+6W@WRt}&m`oq?tGvEQlb%wx*?AlMRkiqdp~wWNCe)$dCm{dI)?QhYt@<aJL@>sopw&n;Ry@$#!W^d-Pz7!Ur(L(r~(icWdhYVphVI>mm+a~X2%PBM63Ak9sh-Ig$p81Qq82Cl@YudU;r}7uKLGP89LOc=cN8`26@e^yne)HM%;*A*USi?v(b*$jX51|n!>8Zux$m2-AQHQ3!Ff>0O3teXbL+aN(vh2l3ND3LEvwsEY5_{nRV+u`jDISy6pf~{)`(duRKp^V4GQ)_oZ=>OB~}pLg`79FJ(m{%Fdn|ji^h@!u#P&pJ*M@u_Q5EWgzsRmbauzyv!xX=q$H@FL^|KRxsN?nX|y{g0c-Hv4>(@_BPBcgG}?#{Lc{TodjdHtdJ1@AqG9m^Jc{L>)UMrm9Nc_&#N5nsuRE@Bdv{0y%`RhW|?Vi$qs9BW>{;NZbAuTTh4($leDodXU3h`=Y>(`>S7#?hdYxb%1$PiWO)%*ZUrm1j1`5lE2~h;hR=}^R_d0hCe(0CanD-2g7q8gY-3}(7<O$nv!lB#Y|5bauSYXbd~2ilwiLzj1*&ge`1>>UcA|G@hECNCh}$$zh!fmy3zeD<$+Cghj1kOUGmj#muy1G?zp@u1l}ASpyinPW{G$@?q&TLtJGD(hr{^G<VegACHPt3}iP2)2-h9GPf|of<s6<4CT5cYdNylb!VZIPu)j>E)=z(}tZC+>3p%m-*QgPnCTJ=iuut_0gw&f%9$TzIZwioa3iFO8*^UAsac40k}(0+zIdO-U9Zoj7$3Re^IH3YIb34p`}gCNJ*Xe_Hf5o2El!P&L`R+DK!hrsVSPO~+%n}@P5^Op!+^@2}Z`UKPy4uE(1XUjWyyN6Mhr_1UxjwU{Sn#=Yr8>O2Uey@t5U6@Uo?b0me*xG8mbO&UtmTn>^Mwe}NqJzD_cI0R(JWys~Wm+rAc3+=G$L0`4(Kuoo{1En=rAF!9x<`d19Y{cGW$3E*#}e7&35>_XG^RcsMrL^ulSp_)y6&FDY2ERG)J4R_O}-%+x`M0@kRg>s#a#UWda~KRID?OspO~EN#>Hy9?ha+_up}~TLRm_AGooN984IdcIJjGGWRw~jtecY$AUiu<;F_?M;US&(wQ5NrJKGuwJ^sdWOMNE8xP)`wvn#X90BJKZP??1|8hS;`Uz%)*w6<k0?W)3)ax#CKw>PTOLmtJD_gNPwZ4)v*Kh$Mcv@&u=Ng(pJU1}zvfHc?}P$ZN{G~UOyvnz4fN+~N8bg<T(X_tsle?jM5tq>6#9poWquLhA`tKB@@Kt{JE6#Y$xF_di@8qpZn*|A-=Y-K&+{3m|FB-*)e{m=Y<VMy#3#As=zSxfzty(9$GOybe@ue)Qm9kWjkwm^l5m1=p!302}h(`zQ4XZ3<#o;i1vrOug@D;`Ql7rhdw#c1Wul&q3Nrk8FS``#SE{C*N36v#e7U<~I<)4#9Q_1w_0{F>-@?6`D08({NveHDgeG%h|X{Hce>3wRX;NsG@0OQ@fy)J-QpZJz<vA_Gh&hD1~GVA!4JW*Z#p-!DXGs)ia=SKE>!y4=Ke@GGWn1@`o__d1yAZmc~V4m&r@Q<{2^1?zNB24kAzeEc4ecneY_nZdTUC6EXd@{wU!<26*iy8r#ilPW+5z~t*h>IEEzTm{F6;URHl^#inm-mbLGx+Ib~hnJP<>O5`rzB=EZ_P+YNhU&|q==*=@seSeS?|=O-7v}k4Fsv5s-d8f8oo6S9Kv6E?Bd6tQFSEZ1EV7?m&}Y^Qd-}-d*;wUNOGP539jd%%j?J(`Oowf%icVQzLIa_rKgc8Iq!~y=UkG3YS<w{}l7y(lxyndXE_m|Oz=%U$<I|obWssY6=aHkbbjl`k>`Xp;7wSO6g>$gqvuamY57)jCLtoEPa<K<%D(3qRgtjb%x+zfP>}`l|rl^@$qO=47mw{Z+W8VW(tQ1zb@IwZDzvB85dyKxaU_{FmV>=@YrT!YEWc79>uHGZ{Xhiev_^(^)8kDT48E;-)*No|=GGW)V&|@Vz(nGs~St)H*=GHoEOE$eW$Y?x#V+-pL7OMYMrQI*j!pcJKDl3j0ytEQ$lo{7<lL{eQ@W?x9I>hEC!%+eplHtxc8?M#L(&4Py??aq)iBsG3tW1IXBBvDH1BzxUt-Nhpx|ZzKPkyHupwG1*qq!_zZg)MO(z!g;A%;+0^ZCe<wcTAUUQ*>IV0Ls7*6e^>xrzj`*XVhIg3xR;bAB;9-pO}*hg-$ctrt`A=NY}`p%#~14G@vbwDAqOOaGmzORsTZ&tFU&*ox30=SX}5b^o;=s3&Xffl?3{52>3WqG4vJMI1k6AC(i%mlWT*Z!&%k$uyD<%d(B~c}9gdvs|Mz*muY(3AJ75BnsK56U8_*y||qfjKtDpXk}KZB`{{y+*nnh$U0liyS2We{o$lbk!hAsm}<3qhv(sV-*DDxUw$&{eysS37PtK>+cmXfk9zv~Ql8=#T^sagDKCP`fN^Mrl6QDn07rtugns%WN>*5M@W=Xf_f%cul9CX}$-+GBF{gbhVedO*{b+GT(&~n>FM$k%2r0Ld`Pt*n1aUAt%jP~gX@&>oXP4ew;>(!)&^`vVSEC62kZVXPM2h1zo5c6Z?p2A_(R4Y9bj?mm`DvfAM8S{3IH(v{)~YeZ4{%5N-zg>t5J+PpzEUTNKj|h{RDGpQWq;45I$FYxdC~%qBA*+j_<bK%U&Du6{5QaVJR+)HSgT#Xzq#)J^y=3ezOGQ+(WIw^4KyF2(nr75tTT<PS@7`rlM#k*Vr2JFrA{O*W11L~)bRYo?LL9c%Jr3;c;k_>g>?ck*piUqh+JPTNpT(rtVB9xcOHKtFI}@BBwM;@j{43ZhH)~L=J21iR6#m^Q|5*XE~hYfb{;c&#Jw>)Z;aV_Ka2}!PT5kX5Ufd>+U6?8*2>eObi+1nFiwVH4xlsZ&01F|G#_SE4Hg+4>x2^EBpqHBj5oe6&i#Zkz(ctvPhChuG7-v-ed&ccb_H=G*Ot;161?(qtEu#+fpU=v3>m8!jp#-_kLs=~u8!CF@HUMIx8Z24d?F9bXD-n?!&~TxE|Z`QF-j;z3<fwusn;Z3%-xi6U0GFW22gS+;jlrugz(e^4V)YN`zF>lwIWS!v_HL^mr%vNTM`rCM<H9Y3`8^Ixyqu;C^mZqSmtIyb%tHdqJXr+z*M@ObZBcOe4i#$FLLKdgwBO?P@0>}%<}jY^78nwA<iFjf)VEeKvPrJKIYg8oVz3RdHj6yGp9MD$!%_xtxvN0^qI0Hn7Oj&%@gL55MLl`>eNiIR_3m!MJ6ST;Pl*M_I&k+8|5FCU7Dn8Pw8uu0RF&`ly&`4$>m2*q1Sr0cdd(jDpUa0@9jI8Lg!og{Y-|{2NfZ9QHly(R>cBxF@fxQCJr!Ec$Et`HeoS?T)?2brKK>{rP#&JTb>T9Fi#HcJ<4zXj;F(Jc>3m>o({h8>EtYU1h_}u{6wo#aqCm&uB??L>vr%T1vkW@Li-e7tc!FG)I(MIkw>^nN~fLIkI#dmM+MFhszAV;?N63qJ>>p7%aP)i|E#`D?^`rc;-dFec}$ge<Q9~F>*{U3G`X)E?7DiO;Gmp~FZHy-Ra()C7gXw?5s{jBFAg}1%S0)OYj&BC8X#&VE0kK1fDEB130<K#;S+IitdMyNd85F|b-!HhjLHnL7Qq@VPLVc6AD~y(ocd_H7_?5KH@G<m)60?}lv<V%Eng1dXv`))t$J~<h;UO+s_%(Vfit(d_`wo#rv!9kpH&ke4!&mwhsxpuW*hEc9OXsAsEB6O1#m;0iAWE>`q8>t!a1kvUQSk}J*(r2?65fIp5X;drXwoC%10!vbDwhM0v#0v+UYubmQ9D><)|n22VdsMm$1s6A;BMdFC)XQ&X8Zs<I0N}t<){I%<2I*GF_Y<cuh<`znw|0;9hcyN%A?MthA(y^l!$Qfmm{*rB#_SyQ8NppQ3o#m0-zQYzvnEU2ELFJmKU+eWl#luCkT~AW_IXkH5;>A+zFQPr105<J~sbH|KAXF5V*jm>Z<+3#;`tIXLT?_mpSdzoyF`-$mQp7+xpoWR;AaUOoR;D!Af(n84*)as&FCXtMHtovm^MIt7!^9q1d_z3eb&eyFwgZ{L0-_Ox0c)TNy^l>NyCaO(H2n@M4xjKBLJGYdSi2~=~KY9n+9!i{n82>n8yx?Gik5>bgG!*JG~;e<aY@pL3zi-tj;wV}^nIH^74%4*=;bH34KI03K37cUuQ@evxvRcUXuE;N6fu~hX2Ih>(}tW9|cFSz$RDzhrc$2s_^igHNq6`ga-P-sO&uHU$C5`X9uui#&^w5&XUjC1o9FUwRybfQ-n7d3&j#P*O+fsK8<e)WLAtYihkNS7wwGdE`>qrm+cPkLEdMLhtl0J&Y~W&nCHmZu!E%xMoZH54?wdca?~yb05v9?i@ijd^3HMl|+m>8~E{RIb*YKD!Dpj2@bkv!g;eigpQBb`3ZpvGq9^UOyRSaXLfp?6u(^N#S8q$@^|l2IdC$(D7p`xfptVrBrov+Xh_~#6J7Ff8{%Dj9zST@qF0UKDjZ}p>VzriQ;gWkuTYIeP8=o#5ki*?v5+pY$4sq1PJ6k1R*o&S5`Y6uaDP@V>x?4P-!zXytnh|R$WM>HW=Ltq@eON)m_u1l7#ByG&evQCS+e>Rpk;SLO#0$ac&Ey3F+r3F@e~hvs>kgl>!e@8{tcmCIeExcq3c>P&h7oie_ccasAinXI^0Cj~&I!^@M$#i~{$_iGplS&Qd$oBydW9(hr&<$g|AfNr~2oE+h*x;^-Bc5KB)1-Yv@q=0S4{)w^Z%@^92HbQ5FsOylT_y3!k1MmY_#Zm<vjtaxL}aiUeM3X3EwvygJ$*=CRG5;8jKoJC^!6gZB<HZ9Z&?>D&3JM?8k@ExwjITI4=`>+`3n`vCsuNkb1wQZLg_jKScUfI>#ty%CjIPS6M;+;#9^exl-9AxL?soP#fw-gfGvd5M4jVyyj?R533Dj&kIY2IoH*#JSLkpJDfIp<@A8gLe_z^KUozmXovFwpOpWX}sh5Sez^(yotW%phKCz&uX28_`jDCZ}M56WbY{Mg3KI@TS>T^5F%`P=vcY;+}5zn5t?e_c81B*~+Kwq1P>|`)g2zQ2&R-wu&ok4!X%!-KB?`(nhId-p%S8F0M0*IO2HZ&?NCM&yBX(va{}4zVPox@1*oCk7ca<pw&)K-*fWSkR?kg3L8rQs=H92Y9JOtiKM_f)rmNQGBT-^)fcJH4Rw<!G{TX4<=Ec5A;pczNUrnmRQ}Ts3cQ1daFAsyxz${K8tCp4&<xrnO8bhtbt$Y?&-PJZ=EeJ!JA8azd{;J6Utvd}@I^VG@m@&}dz0doF-Y@ha4pArX%$(m6a{<xcx<YBtGOe+y(9o)yVn^2{Z({YnzZ#{vKme$fm|o8%Ofjiof)}aypov0jtq5kHA`j6cz3=RX9c^L@T9%wL!FsM<9)*Ea}^HrD$Zbnf%o-H;)T}bjE_j&kUY6agb4;E!o(8?(llC9Rhf!&Wu<=hJT;sK73qkG^qG3E%8lM`>Qa4P`*c@cqU}vT+gbHh@ta%%GTr5Z6+dZQ_R7n)=9*=R%+@WnSwjw)x~JzL0_cBs%}HK&*|F^TJ4)jzpL)+K)~}*ld0|PMwIVn1pR5V!Emw;{G)PFVPKIJxm>fqqS>qI8{X&}KEJmuy(D9Gf3d#Wpk&Yw~+!9@Lckw?bp8+1cK{C(M8=4iC%v-=SW9QTZs&PQOTMbwh<9ml_%@gn48UKCRWQ}N|GZuJD7|WzQ(ypd&#oEngO5JM-W&~Vg%efX+VYWLfEkeE|YF-jCFE5*H0JBg1UKsQ}bDCvCUD%3~Zgt#<+NCzs<g(ebWS|U7+c&61YIz2!{7Aq#b5$n}kbBH`J+eIP{6PEpn6~m&tF^rU;TfUw0fSZddT_acYEXpo2h7TTn-<^!lT^>h75IdDeC7vxY6KM%7xD=U@=tYewjy7lb$Up?LPg=rwOf|x!p%*XxnUPgNRLZR*iSw?qVd=^e=#}Cs9z80w7Kp(^moyB%oOsdO1YM^cxERIJo;p5R&2O-_!-gKBT_~!lG9nEL)=A}?l@m_K!mz%`|jSW?vZ)%petiR4$d<;buNLjV{vevfvdCu$VYy3>AqEQlKu<dS9Raf9Hs2KDq~N`8t~uYqYvV7B!K?fx%Ru`c1nwPqzT&typvoZbHH?+2G~5oV@d)Ps!kkuiPt}u)}T`i+IEUT`@DIGHgs9khRg+2RCuO(`xG?8>-l_xQs?kFK`nvTFQIJH!G`RBit{LC*pR%7LfL}K9E(Hq589Ra2TsaBSbk!vG7Z5rMiKRtLu2Ks300@FsD0HTqC!M^3_mts{$3w|z{^#xy)~F~Y8PO9kgSBA`qoq*Z#Tu1A=rJn^(_CxWwSDpjha7j4WsEXNp)zJ2(-po44cINdcuYB_`6t-xqGtQ*s|8!Oth=&tc7xlV&_2Zi|4pa684nb*rVOj83*<V!O-^-@{*ERfKj7;|FEC$+3C*juoIqYkm@Io57kmDJ6J2<sh3_@8Fw|crizB-K5x+<G`?hB9G@Jrd7aFUY52PX?@bkFr!7tn!u<6Edt>nIlFH9G2x<rW@5(1eBwaDHjM~ebd)c%OUWRWUB~_E^RXH4auu$a9uKjxakd6K89zx13%Kn9DU+i#L8uw(Zt2@`3w)xgM{zoe$Ew1-7;{rHDL%H8-`OBSnp==gJ?~|OR2CVS-Qgh3oA@@Q7B6KDW^~*m-cY><aE4vUYr-tFOb}onRW_qo;7PIh%-XFvqB>$y^KzUrX!!uJwZ>!Y94#?-!mnxNAB<|{DJMTz+EE*ip<y`26{ffUED<$Q^z9~^fA;#&tfSH4nRh+9T`y1rctkxuwP~Q|9&f~AGd_k!>Gs=oEP(7~SAjy$(HRTZ1qlk1#Af`(?GeKcpq>4^BLy~WnR;MwpRTDnx>8<Y;as_m%&!j?EN#q&<Za$+dOR}HHZ%F@!TJS>0lj78Kxk5k^Q#qUrJa1JuZXi=D5%9mJFfiR?7!~3_yJ*uc(Y%mc0YYhYm1exvFcF5bs}mJ$?MBJW+8r^)LK_us(H-*X_x>z~d*zwAcQGsJrs~H_;bJa<OLORw%FK<BOLFX~XM$4oILNyMc3)|S+<O6{Z^YcHOLkMbp*D>>Wqml-N9mn*X~o4s)i#IaRhKSNmByfm#RY#8uCKm`IJcc3Iay^DAA!lwzAnait_(@$3#hEU!L>ce;gzdZqME{)MFg8GAtFESfLZQq$f|0p4L}!t$Udem3M@kSQhtQ&SPviPP`!~_L5Bnk@vC<yw4<a1pV(VmhJYlf$q`p-OGdzqq>iF5C>sRot6Karm(z4ne4DkHvX>`G@nu=bvbVumXr_GkG)R8Bzy*h1D?Yx=$NA*NMl|2ngFWHCgG*J}Tcax-@D?FVWZ#|8+ulnbEe8wRgb+q5pv6M&IKGqURZcAN%^dx$vdXy>B2k&ot;JH>>jeY*kG35_Buyd6=D<HetZmXxomZbxZGNwYS(p^=j~RZ3uui2er)>VG`6G)g#x<WOVE{64b!jHt14MJv$srYSLeL7b`8)5G6mh#<sAB<~uf#c*YNLfrN$N5lI7_bhA{=r8cz25p@*z@XD}IOI7)m%GNlJvQl6104+z2WWCr34`>(j~aas~&E%8}1Fx*~r`k$;TzDycx3qhXRYM8HJ0^jUW&mzkRqrw^`7Qk<(8gFLJ@aF!kX$DZ8Tc^t<%?=APaOG%wf^E$+BR&|nG-pvjk>|R7Fr-GHv-53Aur^vtQ=uW}QgwW+Y8ZGwen1|n^{EiYG;Tfczj5I>p%*e<9zosos0xOv>={9J-%tNkannkw&zOgP!q_Z(h;|JcwM0yDa_B!q&=;v63go=@C?>b8-yGEM4uFP!pO;)d<J+ZK&wsLal;I^fzYF_!;Y6&x1p@8bj=erD*m{aN(eW<)uxF}q*s%=Vi(PGGL5)>b>a?P{i!L>(6VyxSTj|w#uosKK7t_2HFw-wSIpo=;0u>C5bfTgsf#cFl9>bGUpPbf35`yJ(P3*M;$V*kUALgxiV@Tk!?Mq*j?s49aaAFI$*d_ZW%wq&!y*QHg7GpOd`L9Ro*L}lew8S|;_u0GE?!h?pY#YI6x)E-~d`u~IEuy1r6=Yt(`AFyA@T;YtBQ~QQuCeq>+lhvZ;Vn>AL<g9{||35cmiGK')
_load_module('montecarlo',
    'c-rk<ZFAd3lK#$LfkUb;fDJK{v&o&A<yK@_-qV$3yCmghi^rlN5)=`E02cuD5}*G2J>5Msm;pe^Ip@BeDwarKrl+T;-=}Bd`~HWrxQs8;EUoHv?k$Tlna5Q<@=lAqPQ0VI%nGl#NlLF?CEg;blX9Kr(s;g#(|kA>Ty)+f`Bj=H-sLvU7L~V&^F>^F%Q9Xkm3NzDnRj{5e<Sa9mCjdQinr9E$mhx6a$9@L7y}lCS7pU5A?2;M`Jzk!tXO(w5(C}1PK&%6dKWA7UKfjPmUtUrU#vIV8siYYx2qyc1{+K<OV(bR*M*mF*PDAUF3b47@_?9^+{D>7rXB?_uwZ+)X}yw`-a4*VRpeEL7Z1v9PFTd=GP%`wc_12%8DHaf1tfByTA~vZF3vHMw<@-!q85XrSrd{K$Rf1#K&6jDyW!^kqxanV2)Ofj!Cyy%frp<<j6|Rld>(th9KU@#J39Q}J@eMvtj3?<z}v%e%rig<y=Qn(d*689e*ay_-IJRnuT}ps(B3pXle<l@r+P{kJX{c+suT;u$Z~gqbar|%dw=Zl&zQem9G?9hU2e(}-HU`<9sd37`1rMM1r7<MU&J_sp7T>}*J}`y`HkoKTn4Nd)ZX8y0r&#+%hP3%Eg}!dZoIfQPiRK*Jgx6NFSvMrarkz2a&p9o9bbekC`TX8BN<mi!4nGr|5#9t-@P^<?z~MFgOHj4kNpIPzkGNF?)xp76JLdc!FjyifXY|I0vpT~Q^bgomlrj2;Z+8q%)CVz-;Rg^rHG4nmDFGx{3~vAgXn;`ST7qbWeV6y8L5s-G|Ff`?S58UB?xFf5dP3@tNAKn$*MphELlP*<t&j&48bL~9}axqA1upa?agM(ZM`j%+00AVo1&}%7;_R)9Y~u+T*vb)u1H=~Bl9SN8c4FmV4z+oVXeG;qaP_{g8w!P1#t**Tc%eU+8d?Aj`*o+qBN3fGUHj!k{ld#mE;Mr;!G2227R$ip*N&wTIgOUIW!BVae91lc5-wMcAogc9m3Ln<f-rHKfOBt>Fmwn(eX_9zj@WLqaO_{Ch;9UqxQr#vy*rKd3<zn^8TGa9SmNdoMYryKhbv@KJee9cgcbp|3vIxu6dj?jq|H*7MJwx!|~Y#{e6eGaYmos7FW4^0VjUt{RcGcZMsOZduF|#&(4_dh&8KKj1?ypOA4w;=d8J)=t<$0iD<U8_Ohb5u10{B=8I$lsuBwk5UkU@EUF5+<a_2|JOG!)S5WoP@~{G=Q|4%1g59%p4PbZz*y{-3pl%@@d(8Tk7MW^Q5Zr8CRA7+8OO{K>6>w)*%s&wB8t~ANc$#MiXl%e>pUM;#1`Nr@CrfzN+-;8<%H-!z`zfh%AeLUO2&=N#Uaf|JbCjfvh#HYFG%_~dmNyWV8Z&^jP!EvxAo_lPUs;HlK(V<aJgf9~h!6PW<n77DKW49fdJVpqz52(+F)i<l@AhZ=`}}V(z`D$^mNQcLc;{o-84<=eZ_bX-kI#O7e{!Z@mr0eBH$_@DZH^AlkM(OpNZy>jf6W61_8^hh0o*(yIN`u_p1nPMb^Mk<d}5xq;fy^0q{SAj^BDQaX>JBWpZ9svv~6bMb|5tDwxpMg-4`08$HRd5eDBZrF>E*({AjdR07db8l8-OSZ4wUnk@p&mHey_%91n?ol4NgFzy<NPu%%@Ub6?+&Jo0b8A@_wW?h33%N;Y2btZil;it!gI_G+|&hW<$XK9Vk^Nv{+3Gr(2Qk@5)8_XsF#Z4Q|O^F9A&&->P^7D7j~0TaWanUe!F^o(i{j|`%|AR!d!i<G3j85JXaB;X&x#>ztHNh}NS@+Dj+%z;E3GB(tdkXc+qPmD;mh!sVJ@pGU%@|IZvJjdR_aGxL2Xx*nYu=|uBFOns5LQo~y5~R$pMz9@2On*_VhkqAUU%)n!<c-K9^#0qcx0?)}2&_7q!n%;hH!`|8D<a?!VMGkX12XU-kPRdI0U_!>AtXZsC|!E|lxFXZ&CEUWZd32CV~jMiEdm$;wlpWCmfI`~2xUSg9GF(?Litqd_%0wMvmzu+ttOpOwWa7C3j`Z(r9qJKq=i(E%)&A^J3-c_P0*0@Nyu!vT$o>ZuaY|6qc>onbx|}Pb~8pKE;Y-X$1+z99VjFqARMT^2Z}kb;%u{ug`?nn{sq6`K!eQGFocLwSEs`z@M*Va!0Z0@iYkbzo-=8vf54+g3`<c3V4SWU;wXFWlBZgb7FYA4;lEen(q$=fc>_W~1fIDEYC%SiJX!ol7N_wdToi;Q6+0dzdoM#5!}Mw$s}{f_E3TM#i5t-K8PRcn{~%<YNWZ@w?)QP|nMbA(GH^*2c)ZT63@li8L>WIL0!)s}vM7V4zs;|6a(!*>JMuo6**}omWNCk;@K2A<H_6<n{9|&aVd>!~kUrePeu04GRV%N-3A^j~a%i+;&X&0n?ZjRHKdzEwp`Xc<G9kBgb`Pa%8t=dOH-Um6Y=k+?>j|b2u|1lS0wbFkKuyMQ{>kNqHoPBGyHHD*V{kRBnW$mW*&TarS~2($kA`;iCkPwa1r-*s&9FIEOv6s51mC2&85F$$6*fB{?fm)5j%l=$p$r4ZM}HKcB1ap{EWWIY3~7ducUcq};Jt~nD&h9z1>gaDn;a}rej)Kr&Q%750WdHVaQwlUc4nyoG1Q_pN#fbD2^3(p#{0v6|2|^7sy>pP;*TO^I_R5Kt8`gE4Q<~5+c&WG6)5tAJCRjo$VSBale{zWQh-O+E1jqG#)xM(Wu=ou%ZwtN9E{58B1sfQoXV;>KP3!Nl-HQTbtAP4@}NctN{6rUsZQ4kdA)c1jwE!pj;rgD<zYy-uOuuoTn`YW6G&*MCfy?pVs$ky3|sfTEZ24C#VW35^s@6Jt!7Z4^{VrNWzpyZ`?bxH6#3l=$v&FK)kmeL^mlu5YWh}wC%NH>rh@^VS9M(0{bOqkkf=ghZV4spap1lx%Jg?=TkfjiAP9kux+6{656gxV85rm$daFPfvqzE4LPMk{Gk(&Cci+O{@vddVtM;NPGR0R{Wpc%d6!D7Ve3nx_waqW{P1XP6mlvmx5m3!OIE}ntM0QVK9DPoQqsTiA4Nk2I?-=0%wm8j~L{p>@5Pl#%M3Hu`=t`6L3`j==$qY@b-A8W%*7uHI{s_5;Kr7uz;X^*7lqWmz920=28xKc&Z%Hm5K1)6M1Jsk#-E1hcAmv=qNac)>r(7ZuaWhj4-BC;o4O$UOgg(wVY75YH$V@z=hYV^+d@SFVW%AFl|Jo0g@4)%mF=MEa6VAdzL24)>H>}8cVB=H;6Q2{w?+#Bni}m{O;@F>tjaEWuYMv~D<i>70rD)-w+aw58<C!P|Bmxl1r5upMwL><EglN0wOk2Pp!v}@29)M7mHv>oW;T2Zx_XLTgK(!7#8u0N(5UQOGv_|Y{5P6IGev^#JScQ(3e6q1MHl?e^SbzzU?)c~9cNepxw}<EF{*)c*SIA-bBBDesG$&%2uEP{oiX+r22pdMEU{n!%f@VXrBvaEwPi&G-wWT#diz2POnqgrA0|c81q1#ZAxYhXe@zL9pcgL-^pmeL9-WX6c$%;9}D4<1)=iU}`R&V}vI$S^~^Ee3k!)$@sr<|b(tS(MKFoe1mYB)_M7Szy?_%>2LSxRx(oG83@iK|w5qA7ekr6~o{OGRJx$`7@6X8%LP>I*y>+XzO+>P5<KMcUd>-gz2X|14t@S=J>|=EP|~XsE!WTp>xhVd=aX^5@HYhk^}J@*>xA!VM?#yT#G}VmNw8W?wG~t)t41X?Uy}Xk^iHB>j4bFl=QKAQNMQz%a$4fytaEWTD4aUf;lqNdMR>(+wmQxrgzF5|n{ia6FrKTJn16ro`M6r700_yILBY3q9NcfPSVsVf;DWzOtMS&0{c@NsaB7T5@x?o1&B6OUcBwKsoz4)eqRj)Y-oUM_|`UvXLDo_L3MPA=aJ<p`>S$NJijM8iO@;bFCPZ_(R=5Hai^@4|h8$wbR!JyxwiE)em>D#kKKDy)O_~K!ImZHcFZNA--)8_P5pBnMq+!UCt%#^_ZI5soE@vVav~M%=IU*N>GMkT3Ffy;YP)31OA|ZG#0$HEO_Z!@Mb7w#@#4E%p+$ljdk2R&=xY)JIG2IJ9u@K@lxCe?OIUY84eP*6@h-)(iAQlE&Z*gHW89c9d0l?I4cCzaXDYzdw-l6;9^JQHb;$n9yJa*=_dod#VwJisH8A<9O_8>!;$uLBkj}@Oue5wlUOxqDA)L&k@%MVh$*>HzOC{|8!+5+tooZ!c8mp%D;`oD%^|(gioi-uh0Qi6&vC3~s(p~L{t!9d#@PN6b)1Z`{ty{IXRJR&#(<CY2N#EiL&omc$daLP^Relz%mq)Lr*6!3!`e=3*6mJnWz?lTZx*;cOo;0AVh3PnpC$-(I?-dtEp<8(?d{h19@_qc^HLX-I1p$Z>_+%*H889;?qj;K`PB4){EW2>jg1@;o^44OYl(11Q&HZyEhVN0J>(ubWMezQZXHKsOxlqx4aj7X22%cFg$+0=Qz}UVr4<yA>YGsZPj-IfiGfc$DR&GUYR3UhYUnN`QOV+Y68IjO3E%W=RE5$JI=K|Tp+c&tlP)sKL-M|%Np_v&b8KwqvU^`*7he@&0Vh*7gU={_QM-)4a74!CPdOFa@bFZ8LLLRQJEg}rNUQCsU2(L+{-tab-eX=VfR|JsqBj}sZFyQ$_%1p#-YO}Rawk<5mL;eb;GN7hLxQIQw`GHp1hb#WOV9fWjO72uk{VT8EQMoG+y(3R5aC~Arq~2A#XFX1J?ybe>mhlmux>u+3JdMpDGb9g5^+bnrMsQNJ5@{n6M8(%KDBy$eX7>)>uLDlH=+q{?2H#FSpHA%P7gnPkeU?p*^#4S35%&|fsahzoF5F_>{H`tfVP439jcr{s5~^=09uU&db{zO0^3iy<$2_;=V69cj>r6|4vm?67-%bPhwmJDG*BZe4-uL~Sf@h+RXQ{P!thb1!RV89Ix%E!#8!DJ2iBGyMxM;miCG9VcKX`wl~#G&2hqx<?K6C~t6-GM>o`Sei>W1}q_|NgEC_f2e*VGA^Fc6Hs_2dCG)tJPp_XCzUldsGs>QMq3{mg3xer3!Z{nkXMx~>)P|aYvQNI(kUaKS(mHEJ7$IIa+y(#J$_TP96tirfyj?u8mv(Brrgn24$fUgKz_Nd-#@YpsDQnpKItg*j@3sJlI3ikTTM3j*pMe=oFQ^~Ml2il@L@9%7D%e|Jk*<wTmB%&4|eQ2kHY%aF@wX<9%JO>ooNq6L_jgQiVx*-u)^x>#O9f{+)1t~D<G9A{%jLZB2+q>y>r4cZp3T476#UCiX7{>X15RQ7+07Q~B6gn~U1>8H2bMC6CLp55rVJ`%bt0!@$gbd)>?;N;py7D_HgG+1E=ma~dZTs%r%<{vnA)faAZ5KoHyX-)n^A~nH%s1Edfa^}w4&XPyEY_v*LQ4O?s^{#8kS}}%d62BlpRz}%YprP$LvW`ZQr_+kIBh=C(Fb<yX*XT%s_!o3;W?7GGwMkuGsvNp>V=Pd<GfSeyAnB2dB&yCV;+5|ccF(|QB+ct=46ibW-ynYsXjVyv7-xA4i7OCTg+YTZD6aPU<h?S#18o;ne0znAjF4w8U&0%3q+BaQYKwN!C(p-?}HHSx%L7(#N_rW!^WG!B3UKE9qH+A89TF2Zo-homx#}Pve7~Np{Z41A_-Is)k@LRdsK8>(H>h<(!dj#va2Rws78g5(d7yhj5?KqMvPS=SJ!IkPVA+&NzkYVjpk%TqcRNVouD}Jsf0FQSfTH>bR9EY!l_rW4{!2QpVrB;&{k5$)rt$*z}JHe;mNZa58Fzd8>%R$t5~s1SEu<lX*sCXHTj1|*6b`0wwyY4qNusgF74er2>NMab$dvm@tBdf7LRz72ST;KaWCy3vz*k5)`<c2Hd8CR<fZ*Yq<i3%H8MoCmjU;0rzJbCc$fcLh_|?IC%P^Jeh#|QL#4f_Xcoa1>gCv1V+V^r&AB|_cEzR2D5ERNJYE!7n6gYV-l2@IuvH73X+skSVoaUPo}6P)uuM%V;wfDX!-rlNG%Am_aRwK1U8opOf<y`J=paap3L#xk%ueU~4RJepkf`}i=P5$kdw&FN*7#vQg|2-k9DG$Q8fYaiOBROhzDj|c_O_Dm>GQ@^em^p%vq+?I3r@M`B)SvZBt(vOpN2gHp1UV9XurUWBg$9xA)(=YYI>+L6jY(ZpdM^054Rig8iR&)+>9WpTtm09{t!9#Z)|_*`o;Dn$Gc}dw!d_t6v-HiEf#3Zzat|SWBno0(;BP4CZmF#j?eKm<kXFn#3}DW3{F!!Fm>FG$lZ3g-41PorGcbF#LC68?IkbV)LzFMA&e%zexNps>6DdzrRT0*v3-{}MdD9g>)0t_>)q@XB-u3(K=%6j@C&%uYk&CirB#{P<O!eXK5^Wy9%!!G+<}+?ab7<2z7Si3*y9k}6L>TbbVe7!qT_dVN}<I`%7`GJIx9Y>VT|ISWbs5pd%J@-a=*ltm%aS-CNZ{OXWuom(aW}x2N7dZ>H(EY@43|l)P5RHM&fKv<>caoK1UuLE<TT_%L<#F03oE!3RKp>u&{JmWV*lw6&Dy1^OWNh*A@p>piu)GGSxO{$dEV%l#e<#pr2p`Q==1k@m*St4??RJxmHy0o{yX9HSd`lS}g?UL6dVJMrhiQYl4V*4Hw929yQSaFG?8rbfCMl?}l3zN8B3zQ7<P+vpvdNC3XXTFrld_sbnJnakM%~B|tNx*-xQ<+5y!sn~f72gyp+w7f%%Y9-Omg!Kh-NtEy_QVOJYFRQnn#_Y)^Gc;lwGJ8-%5{)#PlkV|IzH>+VQf2+LWofW|hfR0*MwOtZ0uy*n8E64IM_RqZo*Y;rOreKn}&Za-fmMd7d^bJ7y>~Nztsg;sgb%wZ^w-GY~mITX4)$LRc54&=KWOqDbe3`Gywp6s<_lrfVktG~jE=pG(^mfFT$pa;Bj4C%_z4xQS-Lx@U+-@Te?L3odpucMqW&2f-39XS#-!z?j&a9h3%}$$kK9FKU^I5Y@lm!1#gR%2jriK3AK?g6|=xF#NtQJaUV3YV#7;$i5^|2sugvZ)+-$|iap@VZwcVw-I-8X8t?;hhFSqt@OSL>MXNK@^}4s`H$<j&M;*E$c}Y6!C1fzVed<=NEw@Se(|dpBu9XItUYW1EbshhjR~f0ZRo?p~CUsWax0XZme37Yi?5-;uo_I>r#c8*cZb9(OB;haG{ltv(^b=gYk_UQfENA>Y#V3=k3|8Ngalc-dBh$A#=i(D~cS>?$ChR_0vthWgwKo~yi7LctDOWpyaYq_osAoR9+YK_}B;>L3PB<TZLu7-3J9wQ(v(fuvS~!dkAN_{5`I1r!gu&d@{|t<;9NfJ_?-nAe;sP1c+GKFFo=hwi@c)UovkRccJ+YPAmX#$DXikB+pcO=nuODOVS2rTL+A78;9I%FPj%IH9ku-JpbgWcG`x0W&McVk7kJ3tjY1hgq+A#}^0l>H;d7j{BvOPoR4^Zi_8=mS~UDs+ype+XY$<70nbrY2wCbO>!Rgpn2R%#^>M<ajePA*|47J<#^`(MGm#1bj}@2IIRB!49`tL$I;K;BjD~KAxx6&hvIA<%{>YpWNBg5@MRmWo1|F!&Qcn%gfTKog7-H_4u3z2hWpD0@AMU&F2+7=^dKkQv4zlrXl{}D)PLZ;1x{9x*`&z9t8H*{WIuzR$TX|nCW@6vW$ZD3Pz?j_X;Epdigcc;V^|NhToEg1c?cX~=wlZnBHD4HtvF%Zo}DDDQ=2i^t>lEdF@;Z!Ztph#d7~R=ok-L8>$x4U$<{`DpGFioZ_9+OjmcJ)MYkjXp##>`k19`Ik~MbyLt6v2&bsop7DlAKzV%enqHfxos7kL09a2=%#XaxKYO~u&Wzhz^DLHD_X~-%XIE0pEIoSc~;%HXC)zA1$(nZ&IvdtSig+PH!A+(!dZxhp~1Ed{%zUCpa9RC9<k$7%G5!qR91LYNRU`j5@oFbX@r(>s%1Lmu~a1YccASC_$k*QDgnE-gef87Au=lyK*J6I6-n=Cc@5o_TUbC}yplYOQ^oAn`zXqqdprEgdRfW^*?Z`DNjMkvkOo{}~O=IB~--0bh#O%efsvk)j!x%FOpH`hEc-qMGIedx{)-|_F4`*HyW(k$@pwwKkm#Atl4)q*Y>x&y5UG<8bNB@yCh8LvrBtW26iDg9DNd#Rc^*49S8mC~RCEK1BjximRVs1%Jz*CG}$^Vuh9u8#<A;Dp&evo!p!x8Zl4hNlo^w7gL=-3Ifr7tG5pm{dVYyFgCkJ9!5Wvi<J7UhuoBhOS!_OXPfXZvG}j%zx0z&9m?91Tv0f5>5Y<{dlCnO5}+a92KCN;1|@mAlN}&-1)`v2fp5jkqG?edLypj^CgmtT49x%cOd&Hub~vE2jrrT{dU_&Zb~v>P}{Z(%IDp$WFXPCUOOP!*D<w2G1LD8U-fm|Xt{nk{r5H*D0u#_uW%qxT?5ub&Th}CQVvTnE)0WgOTZ|w@bGc`sC8?KIfUIjdr2v&-Rc959-Vn@*x%gRq#QXDV^PHsT{p4^Hb<Tfo)_|Gs%G?9;x#U1BF&=i;luF}sutyIp2*9f@K;^a6Vt_C_c{(R@X*<mjmot(*gq5pspQ?qJ$7vEu$FG)%kSIw_o;iUbV`~BM32RG4y<@{QgRM-B?I3+03uLn8sd@czQNe-m(n3{gI}K9)ov|n%)2sd!^OnFG2z9U?i6S%O~GYmBi)@0pOsJc*Q|gr0;`~IA_0uh(PU`N9HP?APWw%d0_FDK?e{e&rs{7m_ZD?~tXV5E!qAI7??o|l15(XSiw9D2Zw}wh-r|JWTe<E`-RRVqXJ72FshVyqE16+iWH?Y@iD6MNRnsH0U%`<C9qwzg9i4N(bOi!{as@@(M+hl*GEx4k1CSFWkHc!52?va7JF)bD<%0IlPYOhw%J9BDi7!_hiU+WnfM8Q!y#=|yq;uS!b*5YPyHptfE|RNoh_RW4QXofiKN=!9bql0YLVQJLl0j+WnH9)zRi!R9HJXcV;1v0cmnba1jmt%4-7?C+HhjaDLPtQ;b)R&rpxhh=%@JSIC10va$3V9)+u)(&#X=RbuT?IBqFhR#sia4o^PM_We4k1_8g=tqDu!;|&bUg|)sE!CsY_z`8Y8GBSH*D1FG_}a2gTvM_z%jdRrw%P;^?aDu2d*~F}x};t@90}VhxB#vRVG7H&1Y@>V1iUg$0B^NWX4#9eA6QW;BXj!QClvGN`Dk?@c<t=Df^AN~iNF_vO-WnKh;4=o`PE+F3g3``Db2ptBfFGoQv<R6J9R0yF_fdz4Ln_aM{-mR33I|Lgugru#|X-GUGZV6gfmQ&oRx)aL^A*Yy4Y{YF6p7CG7Q-BIc^jH^EQ2GmQ~_Uo@Hv9w{0a9PwfZXZdIyi$toP}=Bg`ECo5y{b`&bd9q23f1x4t>Tg>xx_>~kb?h`rzFJ@G_G?M?53rR?VE>5pfBT6F1JjG!Rf23Qo0de7GF~GhOYaed&!o3p(U$S5~^0H(8v;~Ftfu#?$H|>f==8ra4OPOKdD}lVYOE3t|*61dL(IV4;5Nh_)!AT-3_PVBf+<6xZP|_Lonp-hV1>*El)h(J(<ntguTR3V0%SgpXiIPOy*YJgGQJsDbb~9c+@Qkvzm(*Fja|`tnzynlpS4_gg?@kZ!>In7It^>WODDoQ?=iXD0l8hRP}uXQ`NZ_Q(7tqO<wFBXj0?dIC9T^9I4|Y2&$fK1V1C(CvB)oF_kXtj|XXspcO~<DZ?-I{!k*2V!KISzN?g>6n-l21^8{q(_p^}S)IMQ*dynrx}}49q8raqC|TF~ETE+5RX8TFNSje8iOd)^f`e1Zb;D50xQUhS3E$Q_WTbnbi>=(nRP<yg5sO0pV|_ckXmS&Pk_M*%R5&S>bh6<jsAOokVzK6ZgcWU<647uJNZ;<8FRU#+3Vzd4d6#o_nIk5nE<cXv*X*83oT}2W<p0XGan@bRnMBF4t}R8*E~Tqh71Llhx~gc5t5lcLZq)iz98v4#A+pYKs1n;LKL`bG)p;xma>cpi4s?B)0AjSh7Ar$*NDIhOdCP$4?5@csvmc|=zev{dca{1TGjngJ4<$x!8wx5@QU!V<P4`+})xiPm7^J+%JDJN)hPZruv|b&nQb&h2^+p{cn>gce1}@n<c;Wbn8ZcQxn5Fv=g*u$DljpQ&_@WchIdZEHb-|gVEF0g&O&TRq&J?AuiTeK21!JOFP_H>tJrGf%7@PiT0@1b!!}+yI&?{UYJ7Kj*a6e|Q${!hF(k=7rV4}}q$n3G(^s9<U=S6~JQ_p7731i0@?%u5G>Ysr?!yN(G7^43J!r0no>UtQz_4)alz71_DKKPaV?BA@qFlJKC6NJ&^H?Hbw4D{WM9p5`v#)7M*hVO6{4!@_jPA@K4*O2cFw|$0XSIa!&S+%T!m=eRy&(#c2;mCNxfsm2g)<jv7{*FAeT|I?UM!oI%=HkH)=7LLpiF0H-y0!Z;AC9~kwqRo1y_yqc?>lx|Gifsu$Mo5@FX$RS=b|!43{ahgg}~?5)k5lYW#9EfrWm}z*uE4F*xO$_mjc|$KA9Y;<J0?bevM01T6&95E;Q}#ceR7IDerh=fD{a?AyPRg$#<T0G|j$y=C?V@h2<b|2uiF2D&Hq`dG0hE{0|@`ss{')
_load_module('report',
    'c-qBW>2l*pa{kY!sKCV7z%+y*rIu!-SWZ~2V^($_ik8L`4w``gNl?TJ1h@bwiPO;$eh9yd|NBw=B>pn%z)4EoGrKEwQ$!tESy`D`c~rr&tn2hK%&yZYDMa|RO0&Z2^{(Tzh&N&yBuQF`EXa#6i}Fy+qq}t$<|0Z&v50aJCJ#}TCd&|=_r!e=htVwk=UhzI$t(_M;%t$n%V@pqW#N3CqhpbZya+OCo#Sg9%|a0^gF93OStw>%@R*3ls91<)P^<`xXoAr&elYXI?II`yh6Pf+Ks=_|eUPOXieN3*(}f5y!XgxtumHjsERDq?%)%2cm9rB`7|zgavkFBX{RSlGX(oc+Dog(oP76Fstg--o0Amp(A`p`-eayqm6#+)8pmrBM0QFgvp{tmtNs(d5bS@&I;%zXAQG1sXy?|O06lg9g1TSO@pic-E;Zs56*`Oqh0g-BXMAY_@^>PwsIV}n%D8gAp$OdzsDSFR?DF(GHt2YPHh40VT1s2QqL13OZFD6h(lf2hcWl<_y&w?VD#z9VNq^eAjX<W{`SAO-duC{f0cV{^r4Lv}iwavwnzjd@&ZRi^{S;d8}$7EL<rrAmttw4x?L9J#I=?ah{n%;vBs_ErAnO>$D>I+)4cfr&9x9Kz}(oA+-t%@hz_8R;Q_GP-1wcczQd($*d4a|=}zd57lN}F{N#k%@pxpu`>GF^nZE3S*4Z070eX^>9?a22pWYgR2F4|$_-304ZHK^CXf<=t7Y_l+1FogDXW-d>$w_`mvB?_D9k{~6!KPz(;dgM$NC{NNq-F0X!8P3W6$Fz}9Cap)Z$0#+dA>p0$%tX^bc97C+|PYNKUj5vzK1Dq^kP(BxFA`7WY@Al)x+qYLYY83sXN80yZAJ9<8hrRRbD=PV+Pcyh}2%TsMolBBkN}Jca{P6zv2K_(v1b(a{D&o*O5&L~t76eaGj_1Lls~b%3>G?oC$KhR=%&H~eqA;!&JOuHYU=H@(-sfKL>ixfAJnNhNBl@*^KYzSB=YsQN`n7t!-YlF8KQA_MXggx>C-FW_!V?At2KKV)b&v(i+*_}R<86sL4<)syH(Ny*4}@{csyuiIQQcWL2QPR;HPkRcMsl9xN}J#*%snPgy`h|Lt7RNa!nod&Nm*_9M1yp-Yz@A7aZ9-#9?huUQY};q(QtMbvKXQ%Ek)-<bOWqirJl5@*Igy2)?K&RQO85xWf5`IZMF_8RaEM2!IbObC<z~<S+PKUAClN&3+Qh%RqJs9?QS)P-rD3dbZ^gp_l8)tru^(USWaevcyNV(BIeeohZEQ9&p(s0hCuH9z8}4%V*g+FdjDc}3>(Vqw=fwJjhr4AiK`-9N-4PyHz(NUGJfC%EFbT%pRdYC-mCrP^h8W(FURD9I1hpPyNma~oCqkbVnl$)s2Xt(da^;%FrN9)F7pTq!xh#g70?C^$N}xV(7I7VHMiIk<FY24S&rL+^ax4L=0O}&kMnRIW^D4*ik|_r43cP`mRRM~=bb7PU4>iv*9J8JI!m`eV7sE$yF!>&WgW<LmDgr)c6}on&+QI1<fuoppxwowLCw3+YxR00U6K1RBLk{Gz01HnXrJAM1q{+Cp6#tyRP!r0?Ce~_OSTgoWevJc{dvH=bo%S{KfMvxgZ|$2A^sotMTG^gvvd+nBI4O-iUJmn2AnN?#>^_sVhDGb6-0{7OM$}dNrG7_dDMJ;Nl%#gMS4fO8P6_B*5GjLR2d9*QLlUnxO}}_2ARZr&==neP>DW4CskE0?-qFDKSFJh=E|_$z%$5lwVy)?+pM0UCF2wZ&`^|C)FO=T7Dc^=Y#m1`G;Iv<Ll(m7PS_O4*Auc&p$?-v+U|yO1P#w|dS>t>$`^L<<cdwH5XtQL2!?P4RJheJHG(HE4+~#5x8)y4*KBAr=lW&vmo)R|W;>ug!ZgcQP*eE``*g~Jkr7tbc+5Q?qCCP{*sO64rfkFm(Ka?ujWJ_saNE-E_ugU4UnnEo2KR;;46ot7<813+;;bN?<Fnk?tZygc+yAgsf3hZ-1ng-&c@TM@H+gB4*lMB7hQs4z${Vu#dU{G)eYqpsv-t^p4H`JO1fOFeV3bB-t~MSl(b$Dc9K+Lvhq+$GA(gqp^E}#+Y^U76D?e~z7TY=~JTX2z%_kHwUzT&k=1((JXc*|xoNLH<MlH~;jZ1E6l&r&ESrDgdVlU}>cxNBpe)xDpM6*%lW#KA@p<!D-=~(au)Ex}q!#6)(ULIRcosuP#x2JC|-Wn(_jp8&h1a^vEH4L$0RP4iVe+<I}gdbVwr?(fd2QixwdX5=hnhhoHpiaD61jD|!e^?FzFeGm;>29pC;l8);%Bc+bv%O~2mL+^>?d@5WsmPTSV6aeFdx|opFso-HGMdw+t!qO-hSqwug4;R`NgzP#$s~P(zV-t+lEBvPdxx$Vc!MLXK!Q<+aI5CTifJ-bf~oig#y^DDkAqFRF6ycXwTi!KZ`{t@fL~?pUA(xGPBU3uQ^}Y_4+6mCkz6=7dIo0UeQRaD8`0W~%kB#3SS?3BR0SPU#EY2^M;#1Itor7XexWkku-mXoR_OmdR`BR|t)MXw^fDqcw#u6;$v&-*(ab&~z1&?(nyr&0O72kD_xeWRM6Q4@P85WRzr@C0s3AQ#9~rB#+^8-3c>n;c1C(@Tqh|$|nleC@cON0LH3V`6S<Y5nB}~$yNSAu6bW5ED>|AnZj6$k)D`)Xw%1J)EfTPheN^I4|HGN-+2dCCt;(+GCB)1!N1~2QIqrv(4=_xCS2k{dyRhr?O%hyLouTQ%XeO1L2tThR+J(km!m<}~H>Pk#;t#`Cv(}Cpp5)3uVR~r9Uf>&;2R%GnagdA@fJRy?t9g+6nuq`1KuMvm^L(4Gx10Likc+gJ$P`UJy<;K`sEA|R+%DJ5d$z5p2Q1y(GQ<?#JW9ODATl9yNhTgM>gC8X>(q`!vTrvdUdfQ}K46P?ZSQ<6IPx2}zcqxTJ(U8LDw(@St0+?-*rFj6x8laH?$r67V1_=Z6P{mK}o!&O$vPJqjEEVQnyT;elaTdl!z{7Mgx#M(jGoid^Ch)~PP2`f3j8m+7L`1Xg>V(Vb$E0)g!vgEtZG@FSb|)oOfq|x;8K6^FCLjw?+5>LlCou^3j!#+xf)ZhtrI{j!9A<-};b_E!q~74}5d)%<F<F+&Vrco+Zu}+nC`^SI^NQu~sA}E}yw?~o$PgXp%0a(VS5zs+iUN$tegT(Q<EoB$-Kiq#tns|QXv6qQ{Q*pO>JOgDi}Z)_siLKgO=de0ct8K!s~n#}B`4tbf*mgWmCS`K50Vk<Ws=K4dLoiN4)qG^LZN!NW-_MkN%~zA-8g_h<&OBXrf>>n)Z#FpEEXq`!bjM;B3!Ntr2mi>KsI9ntMQ)pssc_211r+UAe#vuF{gA_0OW%ir>i(w09M5C3;Ns>`-eh@o+z4<P=r7K>l(%=13MH?_+L%89dQYVJJ1p%18kbDs7fUv5K%0cXEil?N)i+Cr=i#{B~a0n77ijeP|P&J99{nO^J$8_<4}-cP2Rn2MakSM)pR0_+C)f}gRk&IMgA#IfzDVLJ6U<tFpBL25e@EC(S$@!&<-snxbI}gJyB}vAYV}m5t_Q1S~0Nj#ja&pzGo2S5PBYZs8?d&>ti6=;T7yX@a=KU3X`4wRG~z}PHNMM(Q#$ZD%VmY#kMM)wB6Cr0pKowx=Y#Zbg^IJPlG`&5VhJEJ_I|lct<QLEn&G`=u~$rC&pTpl46fQN~F{28hOfUYRsi<E;3u3-%aOIUMTMc9->?{K`g6fRkc5H1v2A{EJ|4DQi>(P9j8E`WcO<p^f{;=6$(YnI)WcE6BBq^It$LK0Jb=05GJ5BWx){>6|6#qvJyy90p*2GIxdv+B{SW?1m2BOE!0%V98+EH609mQcMc%ojGR2I@YtJW=_(0eU#^qruWQ7|93!O&RB)$~-Plg@>t<3@De_n>KtrV)X$N3H3U<;VkY$^SWVYjWL>2TrX8d>%ST~2t2tu^d6vJkEEsF;O<qb1=kmc-mbsp^Zs+J&Asumq&q+KmpCRVsT#rm8{1LYcqzty)K+9jT3bc_;7aZsF8?SQU`AG<yQ9pq3FO78x+YQPd%>lUmebQLtYO&D?%iSHHp$N2uO`nnAVnK?2OT2BB5e5F{6)__Jrq!KLWv!#&RGP0l$e<otqj+$YNw&B(aoz;zM6@EDVcya2#dHc&nE6lZJotQ7aD){Df&0tGZtt+yIS(XtPde{|PJE)IFMy1QkDZ^|pf>pId4|emd48rY*CO*^si^6mj5=O*M{Wk3s?|T6>D@A(%zrtLKVObx-%FLMcor)XGTET^Km<<o=Ha9elzv4pzwn>@~sZ_Qec=ed(W=mwfa;(KZaCUa-N&tLC+<vm*En;X7$P99J!g)S^-|!W`Bpac-Nncp8jL&Dm{PoHo^zGVeO3RK|v>L9II>7`iQ9V{BzWi*USMdxmtYehAjs_}r8LGeJthU3090H^rNwsS8bS*g8j;ff065Aq;eP@f4K}XbvggyRY{rcYVYq0CWmn?^pNB-K^He$;iL6TG3bQ56TwCa{2jF2fCcDrI9JCY9)0;#(naQNo(+%g7(g+QG}i$nvnWrA$>lPRffWi@?AwWX4hPXw!c0GOuI+Nx%>VjP&1f%Ps*_6SBh3$bJ9?JBarGyQP#(qTF#^%cXsgqVnsln>HPehD>A`sPPNNlu#|_sg-jPH%PCw{~W9UY9@*Ujk4~VmrO|-NyFvJj_m7yaedqB>nLEk4Ye@qXb_W_M8Mb)`}UURB2=xVbSG?utb>Ds6UqN5mAGkxAGu0(Q>`i&DCnDCrM`q(JP-1jjFK_Nt1oCEq!U<jqDn<qD&?fg+SiI-ncsOhlLF1#gL<u9BUuePI#4ZIzW9SC(wkY9^v9yV-BRcWeUM<#Zxh6@bo}LvNg5bYV5Bjy>&J_{2ei89U-Lsa1o6n=59H>gAfDCR7{MhK<k9wGDwIcnHX+cppfT%^2+rF93*_G1_@sj2i(Xw;Kpec*5iJ&3@5HLYg~^H%0m;411;*9#q;M8YG)`a(Y{T0wC^iSo0p1Xc?3sGB+{JgxX8Qr=8o)c%>~xJ^}$YGTETJ}ajq|QZ`)^-|Bi005{6}66!gsgX!n(JqH1AA%W+fNsP43uHu9Pi+;$iq^v%Z6wvxL2!PNkLuruNV=c!nMVP_zz!ig3FJfa3vf2{SZro<B|M6iL(t1uw40bF4-Jo1_7`>`r_T8B5ZYI@qDllZfdm2kQ}DJY1x2Z$*zozMT7(0Q>>z)5BoSYEgAOjC)dbI>pF!*o#R3)H~Z9H)AznExS%-DV+TTYLmkB^Fl69UV%ONrlvVvw?+i^+B%dWIZRTH>Gx|lhi478%;=06D5WgU}?i6;`<Lnizh{@T%T7Ss?*AjIVL}iQ`{RN9Q2?dQ+RLpYcxQy&V@{nSh%-W8I)M{%7$V_ed;d5T2T}gUi)n3^H<vxDl+Gzqp>;Aru=sqxuv~MN2b>kt}-Vmng{SOUkZ70)R;3Ja!3M!DqCI!f&KOR(9st|Y(B2^jFyu>szZ6(13N5vW))D!TJe&K2PznqH*22@$|?`{q;P6D3&>R_#Z;-{8%IN)w>|_y#u?X<WMFSuEpixS9%|^XZsnOv321*^*!xFLy=p>H_R4ssg89MA?kJ+C@6_1+r+s8C%TMF@nPn*T9MCd262%Rk6@5x&dU6^>y;9AmIgi1Cv!mS>+<zda+I$+;T1C@>tz^kuTHY!w#FA!&QOZU%?P4npizTm<w+1ifEvbUHahOB{R-L~9BDmH>r#0<b>p#oZxKHGiF@0d@se>jz$?laj8Hp+#w_&K?SK5}uF1t&Uqf+pl1mM&f%S24sRz7z&CF5MRv|H0A+tu_Zqh`O<4V2I{%SQ~?va2v5GH*CVOBsOIjU}cl5r$hA$dTH*i;@?%jg;L*jpd?)<6vG7+-lK43ZKlXc4;2Qww9Wdkhe0-L6u=%pm7e4ROV8xy1bt_lqh-pRGL@QuJiy;M<$@FW)>xyNevMMj~*yYHFawBMx1r1wW$$IBfmp`y-fJ`cL{%0qnTM^r?7qYs+^9Ql2=9aqBJF6dmRocvsP4M|EAuVz%|bBwkVX<DAc49*-;D_rqVuqERJ*MbdeU30hohS1=PW{D(~%*!N}j>nKjZ3^~epU1&a=7bVbLJVRl+1E_Jq`=<nELTFWxf63HfvPu7erFUV5fw{jMn(lxw=&!8?@5+`KCm?ZEi?zb+9XZak&0v1SuRBpJW1b;zUTe@P&){>`lo6|WRCRBh&79K6N39_eSD)6W(meaDFtyf%qP=?PY3^?*RzoR@4rLL%?r;gMTysBwq&f048MXS8F4r??tinOJ+mE}22;q%hoW2`C_Ym(*=SA#LEU+K^rh(nh&DOV1b#jR9i0{`#7{#$$^<UiLfa5CR9J7#tcT%CM76MR(vGu{2>O2n?3RsZ`xq_^e8a_NODn=@pY15rluCYGYHyp=_98vZuoPmcm{-mLH>nTJg7v4lk2BdtN6p)1{0Z5j+Mt0HfC2VpA2fj(6*boWXVv**kGz8st-*RP|X?iBptNT_{FjZkrUkvo-%4<$R*vmjJQ#{uhC=jvKWqCekqn{F#pXq8&OU7^+x*R#*OcNe!Gug-4tZHl2ySE=5BU;p*u?Dp!zd&_m4O70B-s3yYY&8cpbJ1*@#hi~hw^%)MhDJbQ5avm-TwaXmWjVZa--FE<MH|iQ{KMo%#hnPqU-{(gg;Obg+Hdivj_2YIOXU?~XM?FZnW-|uu<yexHaHsALE;1E3(9dHp(I+}ON&Sh?{cLUpK1b%(aUom{P@~HXof^5*xSd<4SjbO|_-DZ*dojIV!FE39*7FNdyKq;(s`w9H3U=45v(xLn4;Q?BGeqWijlHFE+OiQJ7}&KSU(fhvmy^p<(rC=f1zcak^yY3~dB5`?OXGV+U0Yy!z&6kKTKQQtKJ!Zbr!+3nq6X8!HcykWmB~B&)S~wN2~QVPnc=-3KKcgJ2zNVi!TX$E1cHLS>Yd{DdReq{);p4x%5dc20mr=f8mzk|Rwf6{mW3G)VK8I}KEAu<2o^zBwKsf33=mQ0f4GnkKi6qf-Q*105wmg9Luec+#yP|Gq*+kygj;P+z6B{?5W~mh2ovVxd_~7j1sgLVAMnF`_*5O5A^I7mGtb(#Z&dFK*V$0kXuCr`S>x^|^2<p6c>&L9;&fk6eoiv07r5k*F5AD@nlAqR;{C0E_V)DV=HiBuGb8JgUjQRMtoWTTh<-jpis$xFbs@Tn;|^WHKz+Wy0X@;FAf%m`(@9^xAdDCrzh7snUh-3Mq>XVy_lOxE^am48<)-WE!<Q8nR0AU7*A>rXYZ>uO8}+rABc91@X92cNEZ_@<tw#V<;Gd!&Q+5;RNpVwU3DhO>iUFt@h3}M?COA>QaeLa`#xj)?8!)o)WE0{|+sf%G>b3HAl>1TWJ16dEK_`PkamMecfloljORvRQwL9(Y$vt<)eV07!ypV(Gmi3$qG`P3sX8nrX3*C<}8b%#OAWaemc&*eVqr;)Z&s*lGuh>^+NMmBrfrw6;OEi|#+7WExa+!kVGxu8rk51_?Q#z#I#STUoyVCQWW|MWn(}I$cQ0V}4l&l~r{2HPNs1uLDW8<&pR7P{&m3IJiaBls50keosDNoj{jCL*T)~sgLRdBiy(yth(V58nFz)K+?@Fp|E4b65V>m6qSEq<lQmQ<9ykt7d|HF}lWzP=gO-e+Kts;!<X?A`}E1W*f|(on`)l1H#e3ssK9Q-GwFDk%-K`pZ5<mufC+)uk|)aONc(H3Vuld-X6_w*}j}sbO1}r)U1V)Av`GAKspKY=R@}_QUPzTVI+X{89^kzWL?N%`YF(`NBW_`QydKd0BOJb>`ome*F33wrf+>Hg?C|1G@tNr9yQV*Kz73<ukjzzZtrf1{d$SN5%AS;BPk@R}hzHi=D>GHSON7SiQ#L8QONutx7pd9d@pw*PLzd{{bAa>iY')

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

def tab_inputs(res: dict, cfg: ForecastConfig) -> None:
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
        _input_connectivity(mapping)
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


def _input_connectivity(mapping) -> None:
    expanded: set[str] = st.session_state.setdefault("mm_expanded", set())
    tree = charts.mindmap_tree(mapping)

    bar = st.columns([1, 1, 1, 3])
    if bar[0].button("Expand stations"):
        expanded.update(tree[charts.ROOT])
        st.session_state.pop("mm_last", None)
    if bar[1].button("Expand all"):
        expanded.update(k for k, v in tree.items() if v)
        st.session_state.pop("mm_last", None)
    if bar[2].button("Collapse all"):
        expanded.clear()
        st.session_state.pop("mm_last", None)

    event = plot(charts.mindmap(mapping, expanded), width="stretch",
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

    st.caption("Click a node to open or close it. Filled circles have children; "
               "hollow ones are leaves.")

    norm = lambda x: str(x).replace(" ", "")
    view = mapping.copy()
    view["MANIFOLD"] = view.CPS.map(norm) + "_" + view.Manifold.map(norm)
    open_cps = {n.split(":", 1)[1] for n in expanded if n.startswith("cps:")}
    open_man = {n.split(":", 1)[1] for n in expanded if n.startswith("man:")}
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


def page_wedges(res: dict, cfg: ForecastConfig) -> None:
    w = res["wedges"]
    yr = w[w.DATE.dt.year == cfg.report_year]
    if yr.empty:
        st.warning(f"No data in {cfg.report_year}.")
        return

    classes = list(C.EVENT_CLASSES) + ["Future Options"]
    avg = yr[classes].mean()

    cols = st.columns(len(classes))
    for col, name in zip(cols, classes):
        col.metric(name, f"{avg[name]:,.1f}")

    plot(
        charts.wedge_area(yr, classes, f"Agreed target build-up — {cfg.report_year}"))

    steps = _wedge_steps(res, cfg)

    plot(charts.waterfall(steps, f"Wedges — {cfg.report_year}"),
                    width="stretch")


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

def tab_export(cfg: ForecastConfig, res: dict) -> None:
    mc = st.session_state.get("mc_result")

    st.caption("Pick what to include and download a 16:9 deck. Charts are drawn "
               "at slide type sizes rather than scaled-down browser charts, so "
               "they stay readable when projected.")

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
                    item.label, value=not disabled and not item.needs_mc,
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
    if st.button("Build PowerPoint", type="primary"):
        context = {
            "cfg": cfg,
            "res": res,
            "mc": mc,
            "level_waterfall": _level_waterfall,
            "wedge_steps": lambda: _wedge_steps(res, cfg),
        }
        with st.spinner("Rendering slides…"):
            data = RPT.build_deck(selected, context)
        st.session_state["deck"] = data
        st.success(f"Deck ready — {len(data) / 1024:,.0f} KB")

    if st.session_state.get("deck"):
        st.download_button(
            "Download wi_forecast.pptx", st.session_state["deck"],
            file_name=f"wi_forecast_{cfg.report_year}.pptx",
            mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
            type="primary")


def _wedge_steps(res: dict, cfg: ForecastConfig) -> pd.DataFrame:
    """The wedges waterfall, shared by the page and the export."""
    w = res["wedges"]
    yr = w[w.DATE.dt.year == cfg.report_year]
    avg = yr[list(C.EVENT_CLASSES) + ["Future Options"]].mean()
    rows = [{"step": c, "value": avg[c], "kind": "delta"} for c in C.EVENT_CLASSES]
    rows += [{"step": "Total agreed", "value": avg[list(C.EVENT_CLASSES)].sum(),
              "kind": "total"},
             {"step": "Future Options", "value": avg["Future Options"],
              "kind": "delta"},
             {"step": "RMT_OE", "value": yr["TOTAL_RMT_OE"].mean(), "kind": "total"}]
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
        tab_inputs(res, cfg)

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
        tab_export(cfg, res)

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
                 start: str, end: str) -> dict:
    """Manifold-level gap table, CPS roll-up, field totals and daily trend."""
    res = run_forecast(data, key)
    basis = BASIS[basis_label]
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
    }

    # ---- daily trend of the three gaps --------------------------------------
    trend = pd.DataFrame({
        "DATE": field.DATE,
        "Gap 1 · Well capacity": field[basis] - field.TOTAL_SUBSURFACE_AGREED,
        "Gap 2 · Manifold": field.TOTAL_SUBSURFACE_AGREED - field.TOTAL_IIC_TARGET,
        "Gap 3 · CPS": field.TOTAL_IIC_TARGET - field.TOTAL_IIC_END,
    })

    # ---- reservoir view (well-level, no facility allocation) ----------------
    w = inside(res["well"])
    reservoir = (w.groupby(w["Reservoir"].fillna("Unmapped"))
                  [["TOTAL_RMT", "TOTAL_RMT_OE", "TOTAL_WELL_CAPACITY",
                    "TOTAL_SUBSURFACE_AGREED"]].sum() / n_days).reset_index()
    reservoir["Well gap"] = reservoir["TOTAL_SUBSURFACE_AGREED"] - reservoir[basis]

    return {"table": m, "cps": by_cps, "totals": totals, "trend": trend,
            "reservoir": reservoir, "n_days": n_days,
            "start": begin, "end": finish}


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

    total_gap = tot["CPS_INJ"] - tot["BASIS"]
    kpis = [
        ("", f"{bname} demand", tot["BASIS"], "mbd · Δ basis"),
        ("", "Agreed target", tot["AGREED"], f"{tot['AGREED'] / base:.1%} of {bname}"),
        ("green", "Final IIC", tot["CPS_INJ"], f"{tot['CPS_INJ'] / base:.1%} of {bname}"),
        ("red", "Total gap to IIC", -total_gap, f"{-total_gap / base:.1%} of {bname}"),
        ("", f"Well gap (Agreed − {bname})", tot["WELL_GAP"], "= Gap 1 in the gap bridge"),
        ("", f"CPS shortfall vs {bname}", tot["CPS_SF_BASIS"], "each CPS counted once"),
    ]
    out = [GAP_CSS, '<div class="wig"><div class="hdr"><div>',
           f'<h3>{esc(title)}</h3><div class="sub">{esc(subtitle)}</div></div>',
           f'<div class="chip">Δ measured vs <b>{bname}</b></div></div><div class="kpis">']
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
        ("FINAL", "IIC", ""),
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
                                   ("CPS_INJ", "vsep fin")]:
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
               f'<td class="vsep">{f(tot["CPS_INJ"])}</td><td class="vsep"></td>'
               f'<td>{f(tot["WELL_GAP"])}</td><td>{f(tot["MF_SF_AGREED"])}</td>'
               f'<td>{f(tot["MF_SF_BASIS"])}</td><td>{f(tot["CPS_SF_AGREED"])}</td>'
               f'<td>{f(tot["CPS_SF_BASIS"])}</td></tr></tbody></table></div>')
    out.append(f'<div class="foot">Daily averages over {g["n_days"]} forecast days. '
               'Capacities are CAP × OE, the same limits the Outputs cascade uses. '
               f'Well gap = Agreed − {bname} (negative = short, green = above basis). '
               'MF/CPS shortfall = min(capacity − demand, 0) taken each day, then averaged; '
               'they overlap and must not be added to the well gap. '
               f'HIGH = any manifold gap of {threshold:g} mbd or more.</div></div>')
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
        "CPS_INJ": "CPS inj. rate (IIC)", "WELL_GAP": f"Well gap Agreed - {bname}",
        "MF_SF_AGREED": "MF shortfall to Agreed", "MF_SF_BASIS": f"MF shortfall to {bname}",
        "CPS_SF_AGREED": "CPS shortfall to Agreed", "CPS_SF_BASIS": f"CPS shortfall to {bname}",
        "MAN_GAP": "Gap 2 manifold (signed)"})
    keep = ["CPS", "Manifold", "RMT Net", "RMT+OE", "Well capacity", "Agreed target",
            "Max manifold capacity", "Manifold inj. rate", "Max CPS capacity",
            "CPS inj. rate (IIC)", f"Well gap Agreed - {bname}", "MF shortfall to Agreed",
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
                title: str, threshold: float, key: str) -> None:
    g = gap_analysis(data, _cfg_key(cfg), basis_label, str(start), str(end))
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
    total_gap = gap1 + gap2 + gap3
    base = tot["BASIS"] or 1.0
    mc = st.columns(4)
    for col, name, v in zip(mc, ["Gap 1 · Well capacity", "Gap 2 · Manifold",
                                 "Gap 3 · CPS", "Total gap"], [gap1, gap2, gap3, total_gap]):
        col.metric(name, f"{v:,.1f} mbd", f"{v / base:.1%} of {bname}",
                   delta_color="inverse")

    S = charts.STAGE
    steps = [
        {"step": f"{bname}<br>demand", "value": tot["BASIS"], "kind": "total",
         "color": S["RMT_NET"] if basis_label == "RMT Net" else S["RMT_OE"]},
        {"step": "<b>Gap 1</b><br>Well capacity", "value": -gap1, "kind": "delta", "color": S["WELL_LOSS"]},
        {"step": "<b>Gap 2</b><br>Manifold", "value": -gap2, "kind": "delta", "color": S["MAN_LOSS"]},
        {"step": "<b>Gap 3</b><br>CPS", "value": -gap3, "kind": "delta", "color": S["CPS_LOSS"]},
        {"step": "Final<br>IIC", "value": tot["CPS_INJ"], "kind": "total", "color": S["FINAL"]},
    ]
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
        for col, colour in zip(trend.columns[1:], [S["WELL_LOSS"], S["MAN_LOSS"], S["CPS_LOSS"]]):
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

    top = st.columns([1.4, 1, 2.6])
    with top[0]:
        basis_label = st.radio("Gap measured against", list(BASIS), horizontal=True,
                               key="gap_basis_radio",
                               format_func=lambda b: "RMT_OE" if b == "RMT_OE" else "RMT Net",
                               help="RMT Net = what the reservoir needs. RMT_OE = Net plus "
                                    "the OE catch-up. Changes the demand basis, the well gap "
                                    "and the shortfall-to-basis columns.")
    threshold = top[1].number_input("HIGH gap flag, mbd", 1.0, 200.0, 10.0, 1.0,
                                    key="gap_thr")
    top[2].caption(f"Period: the whole forecast, **{first:%d %b %Y} – {last:%d %b %Y}** "
                   f"({field.DATE.nunique()} days). The table is the daily average of the "
                   "same cascade the Outputs tab uses, so it reconciles with it exactly.")

    period, single = st.tabs(["📅  Forecast-period average", "📍  Single date"])
    with period:
        _gap_report(data, cfg, basis_label, first.date(), last.date(),
                    "Capacity Gap Analysis · forecast-period average", threshold, "gp")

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
                    f"Capacity Gap Analysis · {day}", threshold, "gd")


main()
