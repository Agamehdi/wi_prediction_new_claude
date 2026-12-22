"""GitHub-friendly single-file WI Forecast app.

The wi_forecast modules are embedded below (charts rebuilt: bright palette, right-place / activity analysis,
Gantt, constraint-chain area, flying bricks, gap bridge).
Upload this file plus requirements.txt to the ROOT of your GitHub repository.
"""
from __future__ import annotations
import base64 as _base64
import zlib as _zlib
import sys as _sys
import types as _types

# Restore the original Python package in memory, without any folders.
# Streamlit runs this file again on every click and for every open browser, in
# parallel threads. The package is therefore built once per server process, under
# a lock, so no session can import a module that another one is still loading.
import hashlib as _hashlib
import threading as _threading

_EMBEDDED = []

def _load_module(_name, _encoded):
    """Queue one embedded module; _build_package loads them all together."""
    _EMBEDDED.append((_name, _encoded))

def _build_package(_init_encoded):
    _digest = _hashlib.sha256(
        repr((_EMBEDDED, _init_encoded)).encode("utf-8")).hexdigest()
    _lock = _sys.__dict__.setdefault("_wi_forecast_lock", _threading.RLock())
    with _lock:
        _current = _sys.modules.get("wi_forecast")
        if (getattr(_current, "_embedded_digest", None) == _digest
                and all("wi_forecast." + _n in _sys.modules for _n, _ in _EMBEDDED)):
            return
        _package = _types.ModuleType("wi_forecast")
        _package.__package__ = "wi_forecast"
        _package.__path__ = []
        _sys.modules["wi_forecast"] = _package
        for _name, _encoded in _EMBEDDED:
            _fullname = "wi_forecast." + _name
            _mod = _types.ModuleType(_fullname)
            _mod.__package__ = "wi_forecast"
            _mod.__file__ = "<embedded wi_forecast/" + _name + ".py>"
            _sys.modules[_fullname] = _mod
            setattr(_package, _name, _mod)
            _source = _zlib.decompress(_base64.b85decode(_encoded)).decode("utf-8")
            exec(compile(_source, _mod.__file__, "exec"), _mod.__dict__)
        # Initialise public package names after loading dependent modules.
        exec(compile(_zlib.decompress(_base64.b85decode(_init_encoded)).decode("utf-8"),
                     "<embedded wi_forecast/__init__.py>", "exec"), _package.__dict__)
        _package._embedded_digest = _digest   # set last: marks a complete load

_load_module('config',
    'c-o~^QE%He5PsLMI4A?=be861SUafjur6^61FIW2#_})>1TCE`E;K2SlmoTsf8UXm9Jg49Zqb8fk;m^o-raYXrs=v<P-<0+U1zuxT0yN1xCY^YJ2aV4e_=VUW67<{lVou~)4N8fU9jvd8YnpdHC*iwYNPjI<JKAEdnp`PQQ?*wkm7(A8Z<ZstG!WzY9|zeb-cI0q3sMIbSgU4HB26~x!-DiKOKmk=SiBTN$|p0-8nkJ7>IqVjRUTfcHt&Ai8d8?yp-Hp@;n$Fm!?n)lvR=p8!cBACmI%7T1<X98YbZvUJpUI3QURw=sANd%b?LlyeG!l|9=7+#lbj6ez719`9|!Kmi8^oKlz-bm$S>~+3ZC&yGYN&NmSKWo_mp9TxLJ`b0-(jE&2+eoMK&zQlKh(`0xDBV8hK09R-mRxigyLUP0Hww)g3_2;9K~N(mAVC}FaGyJ7DZMAQG-yjs73??L1F07m%$h0YPimY4TX=?CQzTFI3gAzt0x{7L}J<rQ13uHjkSWrUIk7)7aV=(B)YYC1fJS^m@W7;fEtX=?=eY-=F)`+5!gPCC&_LFLa||E|Dke-Cgm207fe+SS6~w-&zna4_cLBWNXiuqBsR4Onl5ZH%a224MinC8ALXOCLW#uQxChJaf>(#7hwvdnE8k@*<y|rnSOSdVM{$F3;eG+QE^-5mys8L+U0eVZO`ZLpt0hEht{IA3x@>*tf1HX4EHw;v?Mk;_A2MYC)ow-CjL5jZyA7+~~HGRM004WwF^TS8r~?Hi%S44XOc+u$iSgq58FK<R&a^OouUE!y-EpE}#;n`@=djjluhqIEHpGsj%i0T2}MYY17ZWVXVl1@>2lum2~(umli*9_7w>#dCN=TdU#@jyrvj|ebJ{kq6-P?$Nj$=o{*!;QzYf=>D9CFNHF$cl8I2I>?(Xo5+7y>HEtRZ)@z+IR~g;5UiRoGPe{M%R6eviz9spvK#vWe1-P!27!#W3xliXLUEN)$Q%Ki$@BHg#c@@6IPNKEx*k$e-EitS71hS2&-Km_T_<|=tHxMS@9gv`{6fOAjG((q(WV{IrAk5<xbkEQ_PNQnj4;z2wr$sg5upYS?{rK*l3?*1oA7vE0iA7mYLFzKh#e!yxIfv}$nDjWrA{>oU1>QOzTPBG5co61uNLPL%1*A%kmSYD^{swJjdKm')
_load_module('io',
    'c-oCuZExE)5dN-T!Kq)Q)KS;2z<>-I=B7^TAqj%mXg?SR!AO+NRTedpisN<t@4KT&y*NobBXuS6c*nbY?zwXqhM%SSawp{%Qc9MKYC~9+6H(QTA+_Q)Q_KiiC1Dr_g_1i$Y0;QQaY~8U)lwNaP)TE@bkNG=%&@FvT667%x}_j+D>WEmn!sP3yK_k<t3qu2nG30S#<V%Nt3j~%IGZgOBqdRJF+HDO&X@DqBAk$Le*GuCoi6*A*{9j{(!O0yZ*Jz-AE-SW#z7GL(O<=WlQ}x8&jJD;aP!7`&0P@mgz&!`anDL#8Db>a$(-f|c|{7AwGX>`gAbx2X3NR_ugM#tGbL(cgJ#w8dpNDnz|-VCSiewg$BF&CAa_i2qU2tam#v(AnGjjoWm0oR_Pi`l?WR=+rbQ`?;Ez<kz(B*@oy37;tcFJvwI_G1t|7@!+~kEdLQa1t=Qj)R>WWpOkYx^!mol^Ig~wa2xw@A^S#6pd1KN&n@h`c?%ct#ss2Y4YRsJZ+c~%P8G3>77kdd4hL~)kWy~AQuGqa^q(YvN7xQg*sxyZ~)8#Ni(TDNI?D8U-6&mJ;fUWk$(YiOMpS|h?!veKlGifBxlLzO7t6@ZLO4`rgaoEut!3B9(5Vc(r^P2xu}0lE9c%7)LBk}4`f?*b9Jv!@V2h$yQx((xJj>h``NByCF38x2?c3eg1n071<`^!T3N{AI$$Y`FwvFT%$+?r+$tUG>6iFhQ+y>a!Ph=6bQXjhNz4>Xp;tGIe}fvHdvzHeJJouC$g=AKpY846<byb+U!@1I_{OzY$?Dc&x|TtM?8tH51Af73zbMOCbaMBv-PoShSV<G-PE7RnH!TPG855c4BuBc&2Q26^45ic4m++oTYHRIzu_VWi?;DUaxzLd9i}O!Krlu6m_T}Sw_VPd?lsaa}~wpr<8=MmvcH+y^$8QM$)R;aV4^7v<u9GpwelWNv<*;j&cIGbMD0n8ZlH<Ie&<7F<q*L$1Yzji}R>W;@NYBG$C05yfEfmo5~}8yydl$d6RKVcaJ&+u}uDXPC=@GO4M}2D~ha`)CYo|Y4Xe4)3<NBM2hM!2!uy!&*f`KQ+<eH$Dq}bkmLA~6wuy4YS1J`Qb5=Psd0zs1cR0o-*xN^F(d#Yq7B>CP|VEO0Bofa|A5=DtW4q^f;55;Hp39s#BNfg=3w9re6R3dXkDS_m(vB_Q~)tVc#2m@kU6!)PhCTekHa!B)q)Al7_sBgU^Di#Vf9*lC`R>G6!>@;aK>2Y@a-j9Sc2-Dmxe`nEPYm?3nBE&_GZxAp^Zc<h|UDH0^-D`0=Tunb(nQWj$#5D9xo;UuM+SdzMC#);o#_V@fd8z<GVriZS4L8!LeF}pJ$hs^m=+VLsIblFI=y&EvKVhOD-iZOgPjD--(79hTday(9zu?JyLpf4`7t5C0$N$KX`AGjgn1$cZde(;-OelU;v^~oGJA8@<7`;ipqOn5Rrp@@0zXhiNk)ffo?S7d|yO^7!KZiz{iLlLCen_6y^@PYf2;PQUI|76~0b>9`q&DdOp4BO|&m3-_sHd`LAWAsGY1*>t8<>rSLfM!%m8Rcb5B)?_lY((P;bK{|l+t_I&r7qMmN}dF4m513Z4Zy(M2Nd8ZRH1&TqcspP4wwPP7OG!+aYp<7S1ga+xBh-xZ`ieqJMSqVsKBPv$9NtEyhmYMR<ac<`Zb~I=RHmB}ty^o{RHiM>5y%+dn!7pOh#sLbazCos8exVbha7yu#i7?pO_Bx8sMv3VxCm`zF!@e4+QOAuT*YI=2;Bwb4J$&K1otnX@W?g-vxCd(2wxiO#0klEILym`~*Qx3&yrm6L{XJR$Xuu3A9sre5h!!c}(hpdECg-`QxZz*{JJC@xdXk%+U(T=F8f`Ts`z?n)?_MAiI2%lkq`St3kkc9btZ4zG_)Z!e$-yIIlLnQg4y2o3k|7rEmHJ+FKgnmKm6Ipb1ValRi$Ah53d4Be<QYXnGx(e5M_gsq+T41=I$k+>PS=RB;8gG*q$l37')
_load_module('engine',
    'c-pO5ZExE+68`RA!P5d;sdbe04!Z~V>IK}yEs9H>qDe0}7>2?~l+8vaRgp^KEBfDehNRvdZ?CNp#4<S?4(Ih5%JaNardhG&f-B8qa?i5tC@*BnGe*`-u!3qXMK~JGNJ_chq-92OS!g0ta_tBsAiO5W<k~G@QB3p5O<t3<klWGK+iE}|d35*B@b6*13&|_Cp?6%C1>uS$EaNwZMYbb(!4xa*STZJD#95heu_k)MMxRSw+$xfR$Si?5lE_#c7wnF+`zYS9_!g(aZ9<Na-pUKy?`Xyoifibaa-p>0R<M*6OvFHE1q@?#M{Zau3r48e;YopRODOz~H&m=y5{^928{xr76s4su3l>F$Z_Q3r2&s+Q)M(_!M7hm(geoHPYAB~7fdTl-lab{W#!{qwT`_tM62w&L6Eo^axU8n%ioDdY#rqHEuiu`{qm%QqkM9;2WJ;Fa)%@%%TFl<fy)p4lXP4&t!@JAqa`xd3J{y9Q*?WAR|7X6qj84vG7Z>>ROvXlfZ#5c?5|)zMtd#|QZnmB{5ym7=*OQ*O0Xg~uP8Ob0O<xyu%O)cNAJE$=<zQX(v`XWOfU=FL?l%$~ZzBu-KPkpU3PuWfPjXh61;=Q<V|K@cCUHiU3egV8H%Z~#R;<v>t5AWGBCvT00`JqvDzGborGmvED?UaATG&^b7J3Tj3e8i5Q)9wJV#eUxjid$pJoQe!U}TuxP{n{(gx`(2l5}jhu{&D%kjy-F>DufaQ(0;&AGimY#$O`$6?x_uL3peM=sw~iVGq;GqO2DFLf#ZoDWlnfZKY-e4zp&Ol(|v4%uRqpT(LCeF^4eNjgee{dU;N$28&Sbm>C11*<vb4zS$`r(+o_h=`9N@NtedW&OyB(v&h5y4Mdl3W^0PZ!^m_>yagC)<BhvCwX?1uv!GH0Qbm&e6`g|NhAwF2n!WijpPyF5Q!`jg+YX7<DujgS(+94mFPth120<=JR4`*&s-qpFMRX%eh~i@B12eF(wO`=kX5a;rPCz)Hs0NwlTlN-B_;~2dA24eWM&pgK#1lnc%`WC9Mrd5y8j^HY1rfv$8kfbI-(fxzCCwnuf_VjNqKEF3H5aw+pE2QEkF^Sf4Uk~Dvf4o3!TrZ%T}bdH%)x1Bo^N)3E7pQZZ7rh=6m)7AE$#nK_ObqeM}p*2E#zsvHe}me?;4)?fuH~nE?GTj_o$cfOvcOStM;@CX`Vxn`E4cpUpj1ChnU#2cBf4WnOGC{rfQd*;AU+X9q-u!J<bs}9!Q=N-+ux1%Z#7SPtM*hFk_LYFk!59O#bovZ$Z%G*jDDmX|hLB2cO%t3C4!-Yfxv9#jA<&De$H>7vMWIQxd`<qc@-wsHLqfiI(IE?)ijZ)Q=%~aPU+pz0`3N@<`@TTw_{7qJ;ca?5y)<1*6FhNJDa3NU%=wFS9L!Vh=eS6Mhc)o=8|?%C_Yf%k2#~asqi6Oo)E?ScIY!<{VH`G~_h0r5ccr3ftk`<XH5Q{fX6vw$0q=LqZA@=>6d46A(w6nqiW;nZJY>hk~-rs~E2b>KMPm>}yNhHNVF2r8es-Epug!0Ul5x6#OaJgSJaTYql8--IJu?u<VwxT#=#_0`ol0q*yDSFytzWTcc0d1KB84p$%&=G359USLZf8NT`qiYKVo3a2Qw(@GNEqlP#`J!%F&56M>atYy|REojE?Coot@rP{m%138tHhJZR+%@t_BcK6NsKap7SK0g*g{sS-Hsn}?Hmf0ah8OBe<gFF-gtivdp6)Wjhch!%Ba?5>*}C;<n&13~PvO}*M%2f)b?B@2vUgS80<aDhBY34>YBL#(l}u!EuN0$?G=kEHj?NQcw=-|F-pBD&W$wEP4@-o;nNFE6+(AiwfhFO@C;3*LN!B8G+g%hyp&hNAMupB{6h176vosl&QKXYCk=sBTOa>{)4~cmzz^RBk-UBFUP68%DNyf`8+ITC4-~-sjzOwY?W}qBXPGQ$d#4NjMGqfCB{G14E|<;`XZ#Yz!xWh!@oF%>{&Iidpl7044o)EAhN5zk?ao26Y)5@^4kRKKp8Fz}-RFX}`!0xi@n|_N}I<#~=KoV%`F*1Ln=#ka;}^@bcs0-;49BMbE^RxXjU8{4Z@p0G7c{#hrdqDRVrq{eI+OwKMM2dpOb8plkoV$gk~iU2(Au1oFzT285tWssW>b=ba^xTD}2peFNlb!>*Qudx(Z=cx10y(}1@?1?(aBkIWID8pQ;A)^!oqu>9;<(zQUBphjA*fPl8D+Hs)O7&H?7x^lotFzElEc70Z%5mQ@G6!Kq0a1v@2U^06ZWV#T@!gl%@lyoQ?RrzrZB+fy@lJY`ngHJ4CsY+0*fF$V>{vItI%e~$F3ZPrQ^MekvrH8xPUbG&v^kJeyoE+I$ACnCSs&2<`2)aGFT{9??rbyPc<#4IQb-Mx=z`9DpuoV1r$^2f?5<3tIhyf<`O9M>31i=BB<KrJ7|KoL`GqI)W7P$JRD{dq-$Oz99kYC+oS5r7IcHM*kc8px9X{p$6l)aDtVed2_kYH#-v;C?PYoHIQTjK0%73;(QYP<gm*S&17!`43-WH1B^xU_d&hK^;u@{uU6@6J*h^Nj0V1qOe{9a_Z`GZ;MT-57oAo)*awY>}C^2x8WD40!LUG|Sx`W^;80T$;Nx$CAT*E1Y1oR+a%bTAE<MD+|9hdFV#1f0y<x_h`s^>AjwvI1d6>1f&=xWuEaEckzR8%OJxy7fjt6(`nPc1`y=(e(IT<l4`3Bz-(FUhP$<HPTfW6xe=jzuQ(ugN^oqKp1TU`{(jp0HmIs6iF*Q!Ebthy%*w4$(=WJqV#GOur>d444J20KRvQ+pIxcvPI^8Fz(?-Tp?NEv3v|LsPb{nnm0CuiPZ8g7O4}F-T1NxobsAhgZ!!-jJKDN#)=yrba()j{C?-+r-Ox?XhyKx%VH_$5Hu%yfw!M6#no&KnpYC2?KawO9uTNDc<rFORW-UM(RncJ&g<M+@iTi+f)a`S58mgU;CtZ7EqXis3VF_#_Ci6{0>#5Cq@DGful!P~j!`aI95=r-ive>?sYF8+RYXZYhSUz^03rtVONh2?NB*uAaq6eJN<)}6XdUQRpo{rZJFy|kp0y*2Tds;SGVeRoy2bbU%IwB7aDo=c10d#z6UPW1b5`FFtL3xMdCKy1X^$8vFsNFUncg9sn*c)Oika2W2_3+l0b3mW@*la?|2=-q~eLm#NdN&f<=Q;@1m-ix^28#t?(u~otN8_-fmCB3(Mt%H0sEA!%2^1`I#_eQ37RPa=02_}Z_TdC%Bc>b!8Xo?Wi<(w_}7NoyEa6h<D=S^fcCI={>op^$lbcoz+MMQy2A?!%duYdN9QY}^WmZ&`xVqt^c-}@-=R4nm=9`fs@*4mgYBpf`J<NgF3R!jK')
_load_module('cascade',
    'c-p-hYj5Mm@w<M-f&pSOp?JP)(4tCofX<dvw|-n~r-wilcq?)#v8G6dOIoK~-QV7s*<HRQ*}edcU`yn3XLjB*J4?&5&Ug?fak(7^St`qd$7#s|E(0D4He}^Wz+Dnl2`^)qz;5%bjN(GDToh4OtR)Mx4FU?j_6CF7Tm&N+3gj!PXZlIDj00~Sdh8CdtzZcj%fW!bXCsn?O@6$YPEY;2$<2?94c{^*t2HY#w&rOZWl89=Ac=Fv%X);JOx_Q#r+~n|yS|%T_~+**1V6oV2=DHvh4<wBt*ZtNUKnXm(x-)YdUg5~(oZZ;I0&tQJ@~OFAKt%X=jp#ifYNjZmSqj1B3m=xkE*f)Vfidx=UGuQo~Bu;ggzMPv9wy}TgD|zb2F6lG=u^8%fo@f<$)%ncxe!wWrYBRmM1hi7)<{;y}I*HE+)6P(_1!Xw)JjuJGES9U41ykpPLWY`1Ah!gzn;HBBZpO!R2&v`}2*4xw*U}fzuSYz9tMGrWY4J2okSbS_R+%$rE8elPoPIUjVg6tc9)j5b=(h71~eDT9cFWyI*ipvv_;j?a%Lk>a)qo)K?VY)HZGI;Bhb*gd$>o3I=V<5s1>e6-6whgBq^yMhb7^GoYlfvB{LLg#>RYiY-G=+Oo|mE``i_Aeb$@rN@rI(7t2-?d6f<q3#i1AwcmdlOE`3n+qF29S^>|LV#ff!Y-_T$!}4j@L!0f_%yyND&c6NgM>>NM_WHqL;;;PT>2r8lP$4w%1eG$0C9$!dZ1?LHU~%+8McaSBN+sOj9nV$UXhQyV(;TzBylQOA|6B{J>|xAR4A%MV<q?EQh*Rd%Fg06v@PFqXP^oHYH~T9JM1kxW*A{oc4XE$>N*<1CL${B2F`usfE6A6G&$0+hNK=WP$x*>M@*!l;go)}sst3Zl)z!~t?igcGs~=H&0(6dir%=R_+D}8R}v=m9+UpS4NHi168TohW9k3O56qS&FG{(I%av{YG_hLLT!6=35GiTyfkX;nt98L7jNHI9>W8!nI<S@tnhuD;a#}d?elNzoq@i^X7kE26p6^U^+LjE@v~4b`I0^kt911@#vM5f3t$(|Q>4FpGd7LhL!v~@+TV+N3Tb7PkS>=hC0nA+tzE|>f?y~mXoc)JgWnisi`Z<K}uw!U){kxmV)$NEODsT==ew4aig}emnaX845YMs&(@C;0%=$Mcl)`Clj?AlX4YT7?i?va>|Fvk|+*9u4$A&YdlW*cysY@?E<NSEkyVjY)Kc_&7CLda9K-jQUGh?yctX7xCYglr)YF|DO3U}SMDEcjC5IAPQLvIP(B85$#lxG-cN^|%+vhmVX0WyO;Oq8wx&$=)2l`SbAjHT=<vfGew(D?-;^ZXtjNGy5+v+hdal0jq=F8OJIE+>{q=E8weKK~|1|r4*J~@gyR2K?VT8%rbs}NXt>QDL`X>!rZtJ1+lIKipdXACwvP!DT^3tmALdefglINs99@*Kt8itS&|&3KcwAeXE>H|YIjns1MWu|R>zF5*n~x5!_Ke%?$g9uQjy6VoV|WCIzDD4*f1~*IXnd|x|mCX75K@$AZ;;<TpD4))1^R0!U|FihoYbW{fLA~QL-!|0S-e*NTqQM=`}GMEH~k~6jEaY>=?FD`S0TN-4?t;phwxB=egD|pdRlMLfZ=5WqTdbrR97NMIX^6!F_-rxGZXXV2e=prKIVyHfO^VsQG~>v9eRX#E@CiG%y^P$AOKYh;ywvkof83ZfcaGuD!7IFiZoQ--N9N9Y?k8!4gnSQ4DCZ6WPCu$pKL5ne{`mjG5i6_I9iQ9QHM94gWAk1kSwCEtRwZu)M;&S#C1ru%L!oJSsE*U7S?UYz_`5b!bT-q3~3rQ!ZSHVZs-H7X*Z+ge5B?BUf2u75dHAA=}3iS4m&VJ&zwUExBcpRk=WB?cAfA#nzswvWdbt7%FiEza6870Jo5$co3ngJZ4EOOWTx#!23=>^?(d}PtojEpj!wnc4q;XfdeK!7(pe*$KJ6{RGMB-MOMtRv&i}!B=XVwtb^*Kh4IpaSllOI-O`6t1Y#Nj9OhX8Mqc_5W5p+9Fr*eAfM_iRh3GZbj#oEk)FJ?98L^By+yhdqICjYIOag<&d1$GC2<aW|h!96-FbmBeMAcoSrr(2f3TA1;wKHhI>gNdEAM#KMDYsDpgPQjeHX(`IW>6LK9#pn#X*&&tgpZ~pb~FGQ+2whDP^c|hb@kpZ)N7&-R`%KpbsggK5^QbNE{qYpE;dXBePG^;N|XbY!x~7{^JhH|!^*2$xLG#>y(^0gyt&8%+VxrUc{?Q$MlUR~+z+AXi33a-b_=zh)|7UtZZ!k-<9gxFoMzO~k;kNm5i?~TItAdGLjZ(Y5WZ&yYHpC@)XT}$`PucwDJ@Xb^DV)A+ohnbEfl%87R6H7Ypkfo9kH#l&Dg??fMv8+r6^zl<t4<${TjmpUu{!fx)1t*xF9WM5RB`6-3m9{8H9A$$kFad1X&TP=ExRut;B>}V9f(WVO59W#Z(ygDOP1;%*1v>kC$Y@taVEzJ{ym_cG0h|*Rhnw2mY%(p(}7zebAClN4PeE9*X&UEV7H%WoUOPAD?m9Q|*TJCmhnl5^YZ==!9R~IFBuy>GNeFK&R_PXzc-#P|~S10jA%d?=mg}2zuain$X(8Q7LvPK%-%6bMK-``<s2(5Mefj-Fs~mmmpIGOc0P~6Tu&_mQkai^)jo16{J=w3OmLEm4~vImQ84-)O#<O4An~svDcw(+&WI<HN?;EqUx^ZX~}cDOTU@&0+!Ard#3tbRM?n>j$Kv{56yybm5L?Aqz6F-w`3BErSeH`VyT#cT;g_~bXLQMI94xZm@BH(*FDHDa_rp=V-P{W?smXPCSe?uGuX_!9r$@Iph=#?#sh1tIt&05wm>j+P`{5FnI5|#_9g8BBSb=5K%%Y|5#aEVQK-Bc(x37FovLcq+HkijHQjAfYJ;RP*!48@FI(3_<IfG2QP0sIb>S7{@}=ZbaQ{On)lmwOjOfRwk->94SF_&8ToD|ysuSH1K8==%LmK<Sk5RNj1EQmZ)`Z;WqO1|rv(c6$Ocl7Q#GJXRw!0Or)2GK=njEW4k}~b=ASLaz+s0=ie$#eW<pc%V{-ix=;d!;yp9Y&ToIWW)xDT7@>B-&s^_72PHi!QYVtVB4p+#Q}74qSU&IA6BJXcg<+}`Esi)h$G%t7W35~y10e=vc%k3a7^ABNT6?RSmy@#PYa7Xt8fa0s<C3~-Opb`~f>_Zjb_34Co&*>T>z4(h?WHvIP-u!Ru5wb$v$s=cm<weM^&xlQWy>a=Coy@!SmS3$KR-Mobi?uV@%)zDNasPjhoI~cxL_buWMnq*CoHpG|G(nh}DoT6CJfrU!bzr(Q9=9jQQ97pXLOHjJnQvpA3VlM0J@`<=ji_a`PE^I;@Nku>Do5eR+>3GDkpNY;k__KvOB*=ei^J^LNhLPrg)dDVI0KVax)_^<u#lx|$ez#+GKA@4Tl&Zwrh;X@gqkVXDHpO1pQ1#B}WMNq43_HTq)^t_p3`;iH8j6w~ozaOZyUytl^@xEz)fJg;@?dLXRJUc?&4z<LipSOoQYXc0+fb%JO&GmXaoQGPOm?sGTd3iCryhD3v3sKH-enI+7_FikF^}!@s}AR6H|hYZOT*J{J)|BEf(7#?mUjC!jz_^L$u^=GA0Idcf`3u0L3jR!m!gPxlGtQg{jz>fv3@x8VDEE;hm_qTp2Oy&xW>o0%V(z|itq*!VttK?$Xvgt=rN6=IEY0WY;g?zu{NPFGVX|tJ8H$kW{*grqetbb^zET(V2_$+LEVhMdV{`3hXqVw)K^b?@2vK@ooUbPw&OVP%ML(0PxNPsotYF@IwWlJ1<X>jpNKbY;oGxXf1fQ`ioAW8&n$8f7*axjfqQTSoI-6x>(Si<T`RARK#OO%izyUI$@gP2nr|agQX6W7FT-Q3rjG~TpCNoNL(@074u2?nh3$pRfvJAodex+l?2xSI^=k#@Z6NHf;1Q3s!>I4D5K*yrJYuwyra(BNY74j4^QT@n&__@Icz+J@x3v~iYk{5JLhw0{Y*^xlWB0Xt>^QIfbnJcSs&_8HEIaXhN%q@rm@a3QPmKx{{+2UM?413;jve!|MU-T`YyeE{QMW9*V8CO2PyLH_#9r2!fPVK?iOq`<JJKE7hFq5=e7y)c1Ib90C7_r=-knC#A>T?hzYR!rZ)+BRSo#ITT;vPqA$$ALulXn2mP#}<=Caq0#<VX<H9@}HlxyhP(~r}p#nZIniO=cqSL`vXI<&i#;r5tR?|mF~j;zl_@%T%qx}blmJj5ECqPRXTmW+cH{#s>at34;Hg^Gq?P)`JI{n}2o*r@>2af-_CI)L_^s`N{~NcQo5FSgp9g0^$*PlIhUGE)zG-QR%sEGk9H1gE29-5Y?^F4dc6Yymo!%EdNx0$;)!vXr{a(npT^RffAwrdolR(E(}!dApKAwZ(ZVp(bEq96|EOGfaBF0n3q*g8rs+)T;w{$zhjN)(t^=ME!jrqoP*)1K{WPz{8>{>$etI^XihChev4Gn0Hz136JGi4b@ZXdgS{aA*MpWQ`cf!uCT?6m>|r?>cs>2mX%bpQEwUOlN+%0dl3%m6G3yf4R)W=!G5fd?U9>$uhWRnh;${C`RcbxVg*!BV=^xU50yHIN{j?pm*KP=ydn$f7&tEV3rC;<sHe(gOYai!0?kgH?L!1rp2)N((#qZUBf_1qn)>MCv`hYEhxPe;TBR{)SjCM&t7K8Z03+~IT?*9rOdI^XS5$V+B~8h+i`7(33RTxJo<yk_h2T%IE6^Fh?vVeMy%xj2?#mjXNi#KM8?cKT2v@ip4qk%TfYnfgR@SkbHU)%^CwqsKf((;nf0z?$u6NT%^Qk$k!5W^Qf-`K_3n4GhFQg$F_6<m%qdi+^+UHQxGvt!+Xt>J;jK9+M+=Da{Zvm;H-T57PHbA{$qhE;pP7k)TRx{Fp=p5zY#2M+jw+ak&`8G4O1RK`6JHJi_pY7sk;P#~SgX%y-RIiITgZ}}9E3!2')
_load_module('charts',
    'c-qB%+j84Tmf$<TA_opn5oL%bDN(m7dPBD5YVW#ihc8n*!DY}O2~rr71RDS)vDAv#r-^;snBB+yk9nU@=`Y!H$xLM8M#}B#sczdOh`gUX_lx5=?-x<J*oyHcTug&F5wj>3=~W<pdyOB1iJzom?azax)o8q11!5eB^Q+Vo*Zv}$`e`r~6Zm@`#o@$Xz?+L8O#{&!FE)WEqS#-};a~sH8{ZS#V6lj9Jh6oCR;lkb=5Y|LpsO%~R-TB1sVl-nY!c`-xDMj&%~cRX^CS|!NP;*F67e+%)`<wyL`<SZw24Ku;&&T3%a*thlTDIFOCcAQ2FvvVW(d=asRLYGx?M-}*k505Ju#2Nsqj}*aTP%~B1yN4pw)Q${9JrY<G^1o!c;7wOEHc88*H5f;wDV5#FsDdWf}C}Myue<7g#IIN?;$*p&CaH-fB3G)0o9Dt<h+<NjGsY8i{bZj^Y%?UPY;&hS4f%G~~0TpI+%NtIcw~6@DUCYxQUi6NU%y|MgTqqXoBUU889HFTo_GH|A09jWD8yVZ<|%Pm|3UKP5s>;cGBb4;ziwZ~vR<3+GX1);&8saq#=7OHYo+C*9Mw)A;4X>zDK(2xgsG&uP59_@{rS2klwcKk}W%t9Nfd;e*$!G>AR%!$*LdKzx4vgC{;j<0y?h@uy&M9i#wDp16oZe*uT@uaW~i{F&2ufAQw>)2B=5W8ggM_D-fj+wow4+0jY&kUzHD<I}Sve%keq+wim@vj1>)Co_K{-#zs^C-m{yKbizx`WQ@(j*m{9VWR<C)KW*744j+L8N$%>sI~C7(I#zulD{?idw&{E(k6{Ii&paM%wL9!Z6B8oYYBf3`kk&vup9Sb4_%(!+Fu9pXgufV&dpVr1~3`i`{GmjdgE{Vayz(-G)xzP98-_Z1D>b>@kCrX<gI@jCj1s&0e%6`&=ZSr7059kO*_-xbPS{Z9>fv;(0}DG61>wJxMhAk4_Ez9F<f?Ymw7&uuSws5eM#UxKnM7s&?`P%1grj$oYl5^R{04SvyA6szuETaf3CCN+yJ}5E$cg8t37k%=!60m{y13h6bf5Ej$*))`Bmh*7Y_pgIrt&~v^dQToL^b~XgjL)7?$g=`|Vcu)N8n|4ZE#rF!MKy6fYlN_Ytk=34nB?@dz*-;7*B96LCPeEAf|s2v_vk2Sg|)SAGmw8ovV(fWsxMiC<x0k@{oAn;$=2{DSxMjwa=N`1RB1?d2!uTp0J2{(A)I9&Yt@6vkp2ETJn;tb#Oa_U@8e>5HkF!As%^5}nD_!Dh|xzqt7H;!mT`@2Q2l;QZ6YFCQ*1U(yc>HSiC=Uc7z%>fIau$wC#*i}xQ(dV2Nx?Zq3}5#tSh{@dl7H={T2K5`p{iu54HPx(QzpCrzaKfQl*@%B^p<JpmaI6l?wF5X|fc>U?0?RNK##*24v-hKF(?fs{BpDx~vU@PHGI+lSxj-i)(g?HO{3%=Vg(JHO6?P>8_A3s0;`1!-Dix-z8z45YF`Q7gI_3Ia-PZuA4xiluJ52pC)<y)geJSFwY#c%JQk6yq1ua_@Ay?*yLdxy_#m~GvGxlp|v<AwTPq4|iRqw1yS7auQ6w&(3{FRe=;;rzFEB|!83^@|dC{SeL<L6TUPLINf+6yn{QcnEr7GM@H=j)qWRyx_*H{YjW^;kL~}_)s$N3wfyo@de2mu01wum0Skkjo``xpVkECYn8&wz$dx%;`pd{*gj*Jd~@;q@=XOyBAki0LF$wPBmJBLR)hQAe0K?aT9hDTxLLbSJ!D$T-3_141@fV=k{fCVTL^0d+A__JW5KHPtG^0o(PC;ga4G;6LAC6?0@UJ@e|!#D7nwIWOeYVx#<02dS-{ByW^W*NxcGGW%exP+UtGL_<4}y$6J(@LPG26rIwjuc?D)9z{DoqUj!%2^@uL0mtkXe`r~$wuM$GOsXW{%DxuI9#e1mK{aUkcwK?83`beujT&G`UC2>AZ-G)F710u(0BVZlh6j(TlZ96ZaqJm;l3&L`|y_+uc?APHQ7u<<+4L6A3?W+Gh%hMa##f`l}Vh*k^vZlcEFytP@Qz@lc~$e01mIHkdD+MhW;kDuMq)BB&Fj-SC6-1gh>m%o}^Ax&NcGXPq#1!8-4QcC={>eVz_E8aqLHzOX9K6}iD$ww$jc+7+>qiN80Zp8+UI}FTylY9-$chNsS0=cQ*f$63Fvt!tZ{!!cY<i_^-pRBFPV!$S%6oz2dcdl?fYSOToz&_CmJFRw?mM<6K(%*3a2xo<RDj{MWN3(DNTMN*gG^ew35KCGw{nURI0~g^*+3g%ywj><@ObjhxDcL~~ZmxpqxkxwbMKB<UYPDL(eK*~*_hIx!)%z7N_0k8XOvES}(zILRg~E_h)I{{h6ZuJe;Ss*5-w-SLs{)L%c)%kyT`3C0$XOvPCAUG(Kb+AoApYU6ux-}L0AZxzY7;cF2PE+J1ylMK%%KU-T5$ke-Xv%`bo=4L0?4TwK4=f!Y`kPdoLpZ`h!@q!c5&YFr_&LjDd-Ls@)6i95Y?L2yl(r`*}!=T_ymX^zzBSU?%?AJ&brSSU(Jo!T$l}mGwpK@1rSG10LdILFVX`MdzxPLyR9SKB{lH?7=O_%=eHSX`VRi>sIA3qr4!_)P686d)X9Mm?gCy_6fm|<VLZB(g$6uZ+^SWw*i7ImHPzJHt<I^tM>llQ6_4I`9^Y-xy;f&-|1)5r*nj2#b}rjZc<lWARKAn-=vsHvz|r!qxees>55E1sjDn>o3xq4a`}C34S#t5mej>?0?TxqTK(E`by|ejwpf-c|9?p3ITmlTcnxeuAn_c>oD|!H;R|-D`=}i!TSaTCmN5N#1hCntF6oC@bHQ{UN6-YP$tqJOv{1tFb{<gt)NZefcDZBuGB~ormVD7Y3oVL&GM93;2Vk%&t0Hp(rc<R@KXAMT?lAPnK`iuEG&O5?MOrsl^bwqD6n?T5iy7@wbf59;|7bTjKzj9GEWinSSwVm`YP|kpew8eiR`0|SS=1-2iN7(}@e8QU}y#GY)C11Cr4>=MmBcNS|RVuJ)V?P{q+rO1)DbHXj993kqDiBm2Ipw4ZjiinN#o1WIYwSQ4`K~~4?;3b%2X4qMK%)a!?h;)9RFmlroB7S~@_Z^hc)##h=|M0<0U=mTwsf1|2RT_oE*%<kZ5BH!aLgX_q#ClbPPH6d)n(R06%X$jd~wMLS_m&2p{zFoS~yXbBy^9Wd7X&64A$@6Y>Z3^pavOg>c5C?P~Ev%ukoK1Ax25d0eR6;o$sc>8CX+)!yL>Su*y)`cB|-Qo&<%fS=4uuui+ZHNv@(B$tIGX&2=Bl9;kWJg7=vx-%8q;Qo_6f=-xWsZo1p+<rdAh0ATz5epAm#90<LOZYzyOq+ri8mW3Ob^;IC#g!xRetnQ&?{?vI(jNuVe!plYw7}Q)POW7ehE#UDb7vmM>%3U|8sA0+XSSr@;d2RBF9?@-e&Az3a%`&~!sl0G`Emb`M$!n{`p>cqE)R|-6SgC5X1}6gO<-6N^Y}TjIJ{rSMBSb(=XFqbPC?@fCq8TH`0sI@dYNEsQZ@z`ho7;D=;=a}M;s)sU@h|tm+-&7FDRQeh5tfk<NYg;mW{b#A@iq@6*w6tEhpnZ5+jRMFH!t*qv<;FenIroHl$N2ZAK}p2$FMo{n0JWjw^L|;OYKd&!Q-)b{Ld0$ChPEPkg%;m&=+MQIGgx~{;a}8z^`gnv)_@8r65BfL=Sjw{sdKE#ktANGlhEs4zgABofyrd30~t0>3z1?hO7CAmHN#j4c1Cj$G&V?UHpi4S_z)#d=}y_B;3H!6lEO#Pq(03sMSJf%R-goXtUnCD^fI$W?_sxH;en!(&G+>yL<ROik85xM<5>dg|sE*6j7(`vW7rAklu`<S@~>HS(EC;6}4Ub-~1}drcPU0Gye)X=s6kT#SNT(JoAx9iG7d`NNpS3!VXQsR2pfd6eLG&l5vZy_Zt?^a0t|?;W-2-BTc1wM@Y*Z2^=J6d1RT_bdB}HH<oTWWzi^5irZ-vB&6S10p^!ekpPCUm9QlppXfP#4MF5-{*Xqgzxd%VKTLx~>i^)9AQX{?+h4Hl>?y5<g_#VDa3>O2kQDpJ(XF8uB(M?GwHA+XhZ#$|+?NGm%@ukksP0|3?Y=VZD-)D}eLw|{-Ygzv?8n?6!yAZ-amo!*<0t+FT?%0S5&0AlkC@0aW1-LACQ|Z~2N0*W;I@E!jUe1^wVCH9wOvBEEm0f?eg$NkFwQ5D04}usM~QI32#x^W$lx5wmhp{<6(fj2dpL0D#F$jlLw*5}YNq*0Nbf}_uJ6LNM&gO?!!?y+@ED;0t?h7;=(rqPH@1l2&W4`32LM3u|C|O*D$Eknpg06JPLa=WtyZ{SI73ncUrQo}dSL4<oF>ZK2;6E%=-|{wo)_*ub^L^Tj-NH}uEo>r?N;Y8$P>B^?qu1LaWN5)*=e&$Ygb$FL|nV}GUW6A!}i3GV{nPr;%CveSRTdQ)$ZAoY|~(7O|@WuoHVc9;;JQg#PG))k(2c=;kxAm^S+uk7m@oDfw+2b6~Y4v?dlnS#TOCy)l>YE^-C8*{UmpTPzqArfrEz%%aj}nDk!J{Up>C9eX$Hz%|XgeQyv5R@8P=1H;}->tpezwcv7SegE93rHu}=nx~e<EknkDWX>IQn&<8m~V25xzcn$;nfN=UmV>CKt^@aC-FjVZ*B8p-I!N8k{%h*{;4)9F0GcW~;u!8s1ZwGRpGS*dgh;yPFi*8OWdJ5podwKxF9rl1X!_E*^y6~n8-|62*jiQ}tIH5RNG;}rg^kja-Wwg7l+TXOWzqmOrBSR!2BZNrR+1TUBS8hLV9lg^iaRsS8Qe(_39FS&Sn5Ujoai&*ln!ui4UG13TRiijLYG+K4dsS?aG0}#)?CXd&TD$iQVS^XJiiv}(z(oTVQ8XeE`V&!*8Z<9QL2!j%nY=pLv>y>!lvG}mVkGyZ<|WTTrmT3S#Z9zXOv@FB&;1hRq1*u6@4m6~OF#Y!Jay*iWujFjFeP3=l43uePR~2)dM8I7X(}8gSatGBizr?NaqLgSO`;v6)Ry!mIhWfLlKoD8;iq{Qp%Qm9Iv(0lY@qCZfCpht+4IVdq&t++*<=x}fipwjEy+>m^+;;5?bfkjz%leQt95HK8VoX)Ajdxphn3n<AUcolZi(I?p)pl806t8?1yUkp&`AJg`LiI0;>F3hzi)wBW*0X|U$c&?Wp@kq82$#gFa{ac29wQDg5Uu99a>vh++eF86Hu$Q&)RQlSgJj<gdb8eNV_v|!E4y}r>I}ayT}o&oYwSIp;R~LBJV}3=hiA2W~4Y#mmiNFPF^w};tmh{zT~9yhmrZ;qK*|dANO8*nQf2&@wH;V0F7y$;7}QxQ>$ymqw?c8x=~l5;KiqJ)}ym&=j5nhqRjngy9aiAJx~2<x6WMcr?~c~{qCL%X4?FO1RkJ2lG;73wzg&%X{Pj7bOO+x_eJVP%!Su=RlO$?+sHfm2!zU%{LZ7*Dww2EoEi04d<v#>#i!*&B*ZA8q;tV)vkcJuF9n+OgU--BZ`kZ}UnI7eQ*!y4tSUA<d%v*nbZeUFb}cn==vdP3htLRE9$4;eM}9dzgA-}@C4;~1$WIl!cN+(@zH^KI8uV%Fl+YjTj;8Nc*AtnZ$v}Wwl+L_X+OQ9jb*x=f49CHXI?yZP53rhTo0bBdW!z`gl8VzG2c6U2R8K#fJX-rJFH61c&BlHmptQg&Y*A%Ka=EkP=HPnl<virNm{<$&3ZN6U?-u&{uDC^R;<w|LQ`gbFo!03oDH!!tMK$#mo@H~}*ROlKPuB#_+VjoMV?<kP>lr=scg-uIPnID4nX^Z?`Q2<6cQd;>tYp)j&PP()Hb=o0|4~SVUVIo=AUk8mfI8H?f$aBt@&`s71$ndl4SYe?6Yb#112_YtZ6!xQ=RP3X{N#@IC8NrCw-7Q>ZHbrM;+eC^ghGGSjPIlN(aCA=1RbmjEN?BNawpI4o@k^oPkGTrG|Q<{S!?OkT-BLlXj%`nniWVROFzKtqAXOy0@-Q;`7Hy~Ck(koJa|o)`nI1*d?dH`%I>yuMOH^xMs|QvL07#@aUj_b6xut-e~bgC>1<(nOV)T;p0v@!@)%9l)z`}iVd0t0r2i|Qv?J|J{Q)g9(@;FYZ7^LFZq1I+@Kht$xt<XL(xWeIG~$SsZHBj*(X;e6W#o-m2?|TnjD`Aki-$<Qp&esW>rtxh7OOo>AHpE2vkjk-0$nQ9{Z!o1lFl)ZC!?F;4!T*1*eS5B%2cK;F3L=1ySrtEvI@h^n_%uwwn8^SgA;Z*k$Ux~#5+Dk9@AB-e>Tq@FmKD@iOK|^B6j-Xj(t^L2D4cfoM0$(J?R$z!e6(<3$*Q*zn0%JbO^}xnz_@kzd&i9#!H1R(QCo(GV=kFP7S%<jNc2rk<XI2)ILjDE7M)+p3gJ7!OfzxL&py~e`H%hTvCQrKrLh?F$IR$78tM_LsUTA#gGL3_G6_wmKH61ASD7eZs7wKA}phaZii#Bhp%k_m=2_}eyCl52fESFupHz&lTcFAn|!0LyB!7@tGg0ciV$1cmIUegrn|w2N~w*X+SkvrPs3|@9{~&;kQWp%;Ap%Z!Ho(RKt)SjQojb<-43b3_G*+33ijQKTmGjkKmoAS<SS5Q43PtzoS->PsM(>s0mK_{KdFhNeRMh_GM<PpFx4+&z1Sq;my7qEr|?%7|2m}bUE*V|19H*B=xoz8NDw(|O(Jw_k`y*()p*mvzR(@#7no8<{KvnGT)a%ROPk2NfN(CVlP-3m9EWze-DS-WRr5n^&YtT<m%yPSTiE2tA%||##sR?5lVJ<3N^UFJESoNnwN7wwmVqWMTR~NmTgYLLa9BnjnZsj+uOsgva<sIEYg9@jYFOiZXbh>1AFyu^-Gb?W8VqS_M9MpEb~-II<BbS0B+{uW^X#Y&BPjY0((s0H)u%a5$?wN-ZhL^VvF%R>0D42D^w^#0FC_9|BRixD<w8{83zfQXCu6Tnuw*5a7Q|=Fuy)Xf)NZwpfl<u1UIGOB0V#80S<DFR=r!&ju5nl#Jd+fp@xd$6nJ>fXbWtxul<7x1oqF#n(r9nB5Mw$|or}kJxBKa|_j4CBk6XhmN;hPZi~DWYgkU2Oi5;e3IL9-^Fw171?Q(WNL$6W3&%BvRI4?0F6x>xCbz6?n?mFPwb=^N)j?heZ9KbOGa&|O{LTEfZhQ>$7(o!}>XTMI*bki*pJdO;(qtmXE4p_`Uw3c&G7ENY|T{D8eG$x*0Rpc8v+0CsGZg$Efdj_7Ny0FugyKBeJRXE~F2@1{cZBKawTChv5zB$-!;rp&jj(?pU?$Kp^mfZ)1XQ<B}9_g?`c2E>{v`K<J`I0L4ugzi+kcSaSAc~pDGzZOj9Bc(%_^&QISj|H8n$qC{5|6cV?1D*=U^X7G851});Ju_PcpZ5vqbfFLq3G&ik%GvWj2Cu5Yw3SQ`r<qadcjFBE_Ez-GmY3uO|SL1S8r>Ec7gTV7u%L>!{?9e9bK^xuk|T4U%!6gK5RQ|*4kMA;b~1jn$)7XYjWOdKW1t>QPh*L_y+E_b`Z#xp$^s^?iitjo_+(Ne89<N@V@WS*@WS5rU!X(BBzqEi9;8OL)#(_N7XSLyL41YDy-PzN`KTn&@)E?7qvGS7hHnu{-!8HiZuKMxbjq7hrtb_PRcPbO3*`fvk02#8dT7|5cGiTx1Vq)W5|^sE_C%NT!JL#FV~(hzwO~rjHwAWYc+J<DVVUT`mK+d6VP20;jH{Pkn0&SYL`CB(ybhylMdPbrGiFKjwReSgn!!4bAi(WfhQm#6t&GBPd%7=OecIX*(^8AyI_tfbg!ijfxiy@WrRMstd!!c4^z@>QjBXd@fYZCyEWZ^*$a6!$0$m<*5*}&S-?<5ZT6(Jc{7+bJ(dSVvL0YmGBI62SME=8LO#Z5V)#_7bC$uf!f0yr8bXf~T8!bID|=S`;D#h>A8`Jte|l<Ur;$5z75Gz_8*UxFOf&mE7{@-Tl~i|VU80>kH}_KR#~2!-<94+2v}RzuRl=N1q_(wXdGbjCcy9rkOShSzC$C%~KvJb(>x;{Ox&#qcriI~vXu2V!#F0O~xc~u|(fo(YkCz|*>D}uOvWZeg^yT=5HUVQRQM-eIMI`IOjbTv}PGHisfA&NW$5EX0ok@hg#E#oSyX?wuww0$aHc)9iO8aB)O#O;m>{Iol7CGdIQvFqp>3m)-Q6DgcY4{1+t((YbDKB!$WXFEe6PCGI#^yaGnn;2C6o8^Tmud>5{S)n{TX<I-Q2Xp<SC2l@-nn;^b2TbQe|y5n;4uirW1<trGdJgwn+dt0B;1(-(-`}nq2_7?1OR<E`Em?8q_tC*(6I0_tl)uRe3}fpkzLRwHacnV?gSW?51+6b<jgfJjOOv0-~e|{Vb{Hm(Ebl?va&T@SN(<3EdWF>Hp^9#xg4|8h)>uXfev3EZzbTpz4-MKN1V@_q^|2X<?KBHlIseAlCOEcnL$6szipPzKCzgJmaL&YZ2+{Tfq+A4Av#J&;c6PF?IyYcY$YlG4We=`2C|tajER?UXU-?aN`PKrFR`5r&C>&yH6m>xvZ~a=7~q}&RgyceVir7i5G?S9kyL?)^p*9>JUSl-k~V_guXN$$V)>rI=8VX}2_XcJD?2INH&+cU!O9YB+!k#jpcjmAQjucV34$E~9e*JZ1n^!r@8;(sR5xjE-y}U1_ue(3hh}AtOTByIN4*kLyc#fx{}G-H?X#Z7(VFCS37lJU^CZo2l8)w{Buiuhy7xE^g82@^f<byhnh|i;F>ySw5mp`&>zc%{pKI|CeL2W^KJbAbm-~HaMFFC~cI!Bo?}sL<6|yuCEGHMbKy5qHXG`;_JZPV1mnkIBM>uY25W@r9HcERU%(8VPWiX+Vjv0I6d8|g#P_#Au&8>u(WCQB6x`PAvu7C}ivU)-W0-|h!Sy4v`N|12OZRDdX5dri#k`CAX0ouLsI8ToVhsqf}6WyM4(x*g!@WM%Vs2$^ocixi$DdC73nOiV#QPaTC;^#gS30M51uzq;f*QozMvCiah-kkc|q<?ta11UjW+;Ga&o#ZUi;xzG&$_~6DO~B+a=$kO2JWtloq<HbfEDrwMcV0S%p4=y|`HadLAqtx@On?_TkpCDgLmwLrtyrYZIL~>NC+FEL5gXy_3K_xYY_`+1wZh2J1xU3pZIeM_+eHan04888fcwVb?~G0mlH3*yNiE&nB;fA>{9#0=&u#eN2x1;}+lRjL0mQ_-(mH_y+bqkpFRjy@11H@PbPu|^F3Z4E7TB*jq5&QY-G`n^7cjw?NfumrBKV+@m!wMc$0ae!hFZX3e?AJt&hAg9EU<?_&jog{L*tHl4Kv9g<2)4p(|~%zHkB<gB#3_yK`-;TIfSj)Ze3vcx@1K?&+T2cBPM%>cEvPW`r#_`5bd&;W}7@TJ9WGXI&N;2a}T<2ZplNnXC`BC9?ec?{%lg~a8Z`_p~Tw~cV*7IGN)aUTXt?_!P-!eF78UxAl0}v)Kc04vs*#@jS)EBT11n9$!7M|kcCU>Hvaf+hAp0(TRbn_;@~t0W~a_>kJ;Mot@ZY)S^;94_90?|`L>V-Zy%4H@v}SHVA7fiw7Y_QgU5JJT8M-nJ-MTU%5LQMa(v~i$JXssG6{zB0%ZnypLMB;61hu+7DM!==xeq?<|LsK66Gnn`J{|GwoAP05U!d4IFjfA@W`a=)}8Cjdb2Z$c}McpE5XAA1&`2{<1ZGDMqQ@7czf#!>A6b00Nlc6MxmW-^Y8)k_w{;D!|pE^<ftA{=EM%z;^(?K%!YG`M+l4~o&<ThJ6i>&E@s%cB|n6%hTVKGyFBm_(B&xbX^Wp=>v0cY-|?R<-QevGL|N{?s`B${Gxt%>{jqG8c6`RI%rtqbFJ*R1GuMCPs!2c7ou1>Rm&mfdWtSb{U}tAFzS43Z&`Yt>y&P$~qY{0<<zPlpD`H#p5ac(5jZ(LD2MdWj5O=AVq4UP~1+s?&7|n-ZOn%xA%<>?{Htq_y`5gfaYT!Mg3xSK8d_zz|1z7DtLn?uau=*bGWTJgm1|LX0F)G=$idAdfEy$>mBr<72N=kV#q97<~32Io#Bv3A7lnNTeo1+dOOXg6(njk5AfLuq4wM3JhDUEo7z7gG$pHVO_!JN0G${bLKc$uhEUIi-}hDFJrn`{xZwq-BXr8r9{s3ytF8`X{<4?@Vhq>IC@HklsptFkLf89AZEWqR8!6%&@>0?-?55kn%v_z13@ndZo3N{OMsNPnGVgDpa%2m|j86A=j=s39h;27+Fv+umP5hG9z}`kMq}V775;2xFAQ%v9Nul=YO{nCJ!VL}<VDKl1m5dLq3b%obOgwNy_@OM;#1MLbykwQtO}ukXp;5-0<)WG$bNs}$?c)S0p7S-#+uJHS23Jm9o56-_0Bi(yHxMQdfPvsFpl%bD#Gzthz(f1kJ$G-Mx&AH{0jO8y+D&D_-C_!ZFC+_+@B9K+=qIMNJB+ZcV7`zIeBMC)M1n-qQ3yA-ZQlHIgC&vpq=9TdQLVS}dBV3>pER_pGo-!E8as;25zr!wSFd1_)R_$5*|414O?2W8B(FV+qW2RGNtLz;Y$8S9i$2IjQ#SG&4|w}6U-OOUNi3d95jb!0HDSqdy)(|J4<oMLT{J}KU*S=d95Qj9quc(7er{s3ITu+ICk$&Mse5&<c?T2DK}d+Ynj@V+iwOE{dI;Px+SY4_r<|N3uspU3<4VYKKD?@@fVo*nMfi&P0ev05GtGx;04o%n0J>z?t#jxq9nHb$=MQj&-ch0=YQY%`<~Q)Zj0jDAKpp6;QqKJX*Lq*<3=gDrMg0ajQ$h}{b%IhVeMQU#BC8W7?R+O3lzJ7u7nv^IRH%u%vU7(1iS;#3AloLbpBgi#ovdb(z*BUN{)q+%0sD*AiPhIWh%wOyc4+1p~>Op!CM+|rT_ICHu3npxnfn1-=X$%!X@8&krY9YSB3F`{FWv0BSQslMi@?GEc)Qg37E3fJ3re(lKmR$0bKy1XiBB*9IkE3PoM$8d7Qhh}=nQrN2WnzharWqKu$;e4nR7x56rR{v3TGtPQmWt9x+6^9C5Jc%B9#&x^MLhu!QA`aUYu-VRV=l~b@J3aD->vS@AIHRz}WDzAnVv3%XE^yZz@n{D->ZNq@vTf;El2$+b9c_RPCD!#<e0aIr^<sfBerbe?zLa7uOU|~w6bHM?T>-Mg3Wv)*eB~+}$bN;9uNGUDnaRJH6z`}zy%FP0vK0Yl)?eal7`@DOSA0~Nw!Xo4>F?>f^y|B~pZ=unz=nk`jYg~+Xga?-u6&Xz4V3JG_93x7L{y*I)(+iPLOLqToX;-4D@S|$?Bi*~1D1Ik<^7BbZ)UzmiMuPhDD;$EXgLa*k&Y}J>QU^$3PNJ3Gqe<|<Pm7GYNe$rfXF6E&GlSgQU0*prBF1>J4|)D!~Okm#5aU2?eb41-j5hR=Hj;Zd|ea6_NbPh&y&n*(Nu4L=JLW@>Czq=rsNte3-rUrVcdTF!c3M|64GP*TEA3VxI`xeRI(5bdq^BlW#7BvwI58bkXl{R?z15yn38WN;j@QD`;aj_^X5K0Y<qk8XP1_Ra(GUTX9oD}<S5+lQsb$Dq*z+BtKe43z0%RzU#zcul@J+Se!4xPDDWdA4$MxNwQ4Qkhj86=9!Vq!UCd!e(0KwW{?#Bn$1F%)%&C6N=^8^)%p(`ziKE;sS?_xn-+Om+_%nt-G$Tx=+Gt#SxV#uWfAjg0>d?yKdumy5fmYMeW<Bb(n*`%>6*PVNq>16%z>hIbHw{*paRBDT={deoyDxxdxh^p|-Uwv2;G6&$OiGA$L`rxWCNq$M0lQLTQs>bp)Y7#JM6#ojSIO_x#Uuz9+*~}RHz)uJ-{iHWaj*b^r#8&!0Y$lL%W>5f-?IBzp|_OIvaOw_wz+iNjdHgr)v${fjGSQz11QgWebyBW&BrBX%3f|3X^0MR><-TdMi*aIK6r{A;2zgMmDRqGCIYi#Rus}<S3qvK9yQkIp_Auw)jXQ&loD3Jl;ITpDV9nVSkyvdb$Fcu!Er`Ei7#qbzMux?E9Hz{!doy9R_ehEF%8i~3<z+!_Tw;#R<_HyO7$!`17LE{;jo3igexC7lFcgo^CnO-wFFISwA;OWC4-<T{+4Y5^vEM=mO4?$cqP5)GKkGyfnBC%ZncM9!+?OKPn}73J08&FN~lmWL2uGW2yCtxbD*0WuguW+6#ViijIh;ahdc5G08ULx`>@82YZc~EvHkhxJ*zowlil2?2@+<-KQd;Ecjnw&H!YabOI!o3X<{?pwK8=*9x^gv*w4_8FQ>Xnwv~TUR*_ESfKxT;p!+>dQbujLlFD*c=ILg3ca17(6)XVp_h!L6&-zwg{7$2Kx5C8EOi^LTDqBF#CXm&>BLhQ)R=H3P4-V7K84Su>8VpmD6KB+x(A%$k2P(98Fu(Z%di#~n%UA2!yNup0?>}AE=dkBKpt}c_)x%S%D5;mJD;p)wx_$VA#tl}e;5~&eMwPNX`B0h4<N>OZ(q-rQ<72m|QR#FrTOnh%9}U8~PjOL0kz%Let*%u1Eu1J~(c3CNrpn^y1?E5Vb4Z%lYNQ&})paQ-C|9gYJ*rTZR<xo6<$Q!x!b916U-)ZQnMfv)3uPc1z-%Qkl!}o68iH05tWSDH5pn)Xpm+=PMs~+_+$nV$rYs^Zf;d`n)NV6BfUl(F`e>>c6i=frxQ>GvX3h|jEz5wGD(_evv$jvmQSACVw(CiC5gutcv&$XqO(AP3pl$oCS^#439V^(E7VoiIuLg0HCmh3MwpG<NCkr2Q|Lj{=*QncL#i`nrAFH@$8LmhQivt>2j5pz8iph{EMA9t#Lgi>MR1~(|$8s!4oAxi1s}}a1E9Fv!Yc9y-e%GS6)OWRqe6$KGtKJ%}Te;-wyXoR-Z_gTBdH;3-xq^DhO6p2+Kv{}cd(*#p&vcI^<${e2u~`AMGJlF<B|+XL<FJjsoJXBm_w10I4^_R+UR`?GJvNcSJimXHrFXMLWha!V%+hZ6#U0<Vx4%)Xc*VM+H~Mey=*jHp1Y}++(E0iWJyCg4x#fp&4uVfYza0BVlYqPxpI>~WlJQv$vin9OuPM)l{}n6gzW2AeIs6(XS8+JAMitIy%&sCnUipiFXV~?R+if+UxBgWuJ}=|kgpL47r~!iD1SDwcN(FP~r`q`N?%gLuPjM8bT4{scpOo6Bd26eg<nE*Jck5<ifnb?HHV08{3c~^520;_Y1$t^@Rq7OhiWM0evko;Td=&<ZDG$vY27Xq8K7Aplc8{{O0p?y&iK)pI;7a%+!f9q7!D*bAj)v!g>pvF*nY)n88FI=>ln3IK1ZiJ-R=IgQ2R)Tm4)(pmIJayI4U5RdTl-DK4<p1C^lRppmG2<K+*EUFov?|H`3kL~#x4!AJ)tPDnFFt%-@#vovjXnO02e;grF_DvYyS*ShFOY6H32vQRJ*S91k_{<O*yPG$2~0NRG{Jc9sHH^o6zH_*(}Z3=r@*fMl%PG{`~Gn`fA;%*wp}9%BfjCJJOURVHf*Sa88!k<_ZwrD4b??It}imwV@x8;UQ4T>u#J^uP@)c<ON~+Mo)|+Q`J{(TbMnLboNc>+_BIYzSyE779d+YsK$^%;Z&dv?QpOnhrRDcj?%NRaE6~?A-`O_AANjr@dmZ8g8{{+!p%RM9S4*QbHG`j0DDY>v+=2Xbl9UuXXC@;aUlR1em|z)gW!04L`j_o9q!jZ?3{H2OkHVR_3~TpVVOLbI;t(<1~Knsvz2hU6Z39TEyR3sk6emKS^XN>s9bND9b*KHWohNW%4D&#^dOB6INSu+gZCe8tuuv!Fjs|veH8MMipqB@td_124;FBfi>BjGFmVU7YAx{_a&TX0(O*RKPQ%^Z+?QGUxpJzs-Q3^1$O*<<>It=*x&S*y*Mks)2`^=}axQ$@MEjh;60jU-iZF<8At{c(ikRdSnGe%t=Rw^WkIg=<crP&1h~hapuoU~jpQ-i(S8s<UYra%=03R_=R-DhVfftXfc@?Mw--+um3CGA+6NWYv-Qg-7N@OH=36lgbzS7N=iuP%+POnILO$Tkq63L!*NHn&SO<XHKEN!&B>S!|HjbCMeT<`*?lgC$ZJ;WAq=YujwZ<;i<kfR&g4Ehbn1*TKd415Di0?N#{auq5_-MlxltR=>$XXbMX-A9aIY#S47y>EFd3}Z2>YF=CqZcuaA4!NqnnZ2zkb!+d)c7TnC%Gw&lX6XxK6;w>kj#V#K?qg4VUfx$XOKO0_4l9O5JMNa$<m4n~NSP8n%U5O27wQ|=EptPp>{-D7!gzA;F*`0D+QJ8B))%YutQOmWl!vhiZ>|T;T+X}#4XG4BTgk<6q4GV|wU=d=Wfyf-+#c~2X6p>e7o4pKId_%|(Y`|dC*v4(NO0ZJrh?oSU;9|B!?pCMhwFSRjTHl)vbGEWm{amkhFk;%qG}yveUPR|&BS;EU1~}oOSLirKwQ8)+t7gTnS?xbjj}P$|Blxg1!j6*ip(XEC6%gty7Ho!fkA19h%%OThpkA(((J%4o`@gGK12js?mkTl!5UA-6+dEz{}YW?N@HB)3ABJt1DfzR3lN$;(d5t<x7hHJm;=uZNBZ$#vWc$)T^&d=<46c-8pQ&gNR-wskSo!&6QIQz?KfSwA}oenN)@ssmyJPPNDO<R$}9dvz(<+})}xnC(TdwdXZaL&rVBrG)t5sz*FW)>un)XXE*`SlsX`F>_lUUJQBY(*7aA^u*KK<pVDmc1ZI6`u+Nb8mRmg!<ka-N#X#@Iz4Pi9ar1Fs2t;QRyzi=XGM)*ekO3jBM%VHB^8j&!y8oL%%JQD^*$hu`*(`)IhqySH{f^LYJ>u3;9ob_B+Yg%OjqMojANwrXs0Ya?OJ{M^3?wpJ6u_wB)3#Xnq#Lc+ZoW0EKO@gvV)}kf~SH!jBXXMnOEqzA*5WXC0Kh`)=kqnqijg!i02xGZHV=@}dsCGweB#gZ(+o(oaKBneMV?DfxT9}}@lP|=o#mV51d27<|nDy9k3uK!{-=PV-@{^I|8V2ZN(9DphYnq6$D?7ZYh~)t6sGkh{s@mJN8HxZ^(S%An+LEoND7r}z^TPQlS}#{tG;G2P2YTL(Vt6>}(3Q;TmR2s-S$lMpv5bjOC4Q;;E7hmy|G<tJkH%-6NoVrIv%9%U35_p3bG{*126GgNpV9BWEmPo>j@ap)whyO2Jp1ea`#);19icgN)+1TO%^%xu<0WL+QCD(6cfl5f33jQ6Mn&e&Tw}oUK=yiE?5%`K5@w_90*F(d3LvM1-S8G7kHWJ(g!_zG&XshuSFzGMkRvotFj~sD(a(S_G-%WVFgs=Hau{e4qa7@!hbd8a%NQ?b62_B7kUO@*b{DS!4{p|>z!2d^-kG4Pp)}hxbCq1_E8+LPR%gIdI59NXPT+j{8vE~}h)6-Xs~pzd)sQ9u@0sboO~?C^#NXr?h%&!oy}v0yt-|QaK_;8oEWGVIk001Kap}NhB$O^3#G5{r9+gh^Z1e6tu*dQs2)85;M4s3YCsQN4WeFK2*a?ofC-Q1*%8|(0T5=+_hI;&dfG}Kv^Ys<0y<rL=<xxuMrKY}XE~xD$Qg>aAXvkvm-<ohud6zlIA7gEPWW;KcEUf7C@ZpBJfl@{cR>S<>QMJ5n*$=zobiL|o%em0m-R0vl<o&Zo-dTDYyDYQe+s^-ZR^%s6Ugxob`O&8x_AC9ia)FtsFcUlkO!<w`FctnUd9GhE=-RjMwwdWdyeuyL0Uj_EZ}}UStRrtn<h1?^F&BURpZ`}D@a~gF5s)0R8yTJxPpZMt5lxUBTra!C*oB`611~bz6Dx{Z1F2`|E38@9IYvj)M*1wg=k~Ll?@*kjybLdL9kBE-*b=?~eiJ=H%JFNd!%!adj@*j4DquM9=#DV9O8NtJk5tZakTmK7tUB$?EvQ#pm_iByxk$<bE>U;bI_nL~OH1V1Wg(ePj9O<b=V&w}=TAEi2nd$=Ka?!#jQE0+@4}NLSa9C1Y3$GWhc(Jawp$ZH9nZ#Jg!7f{|6k#)F_+3?v^z|S<>AoClzT*`!ra3~3IAwX87j;LuXY#(gq)c)4m^);h4k2z+HslM8vrW7TFN-+Pubm}s$c2``7F7@J!1X&m7mI9T0+6}7zO~4{ymD8fOq9VaK1@SrLBG(`|upAf7yAjr-0~KWs}H!REaF9mZ&SOP@&F*lK+!wmw}R?%g&m*^7QQ|!vP__zGK=3d3k-&%=Dx1s#G}mn9VCxD5O-^AXlJdrqKOKtwlXr!y{gmdSXc*yijd+L|H&i83sFcU3D`06`nCh0T{|O+MRO2jS7*Pm15*-?)cxGQQk8OB1d>Y8<7z;-n^r!oVPlU?_I>!w7n|E8?I`Wix2L|0R0qRf3y?s;ahY4)&ad|y095V%v2pRRZt8oe7V}W4H^z*&$54+fEb`bnnz`l0QH3?$p6e;JA*ECR*^uL#Or3<!dbzB=|fk2IK(=t0U-S}ZpLbgN)vA6D1`HwoZrPQxW4!1jL@Tjo?_H|i*^e`W*WuApj&=-!1ItN0#r&P0{K%n`w3Bne0nI8jN}##jcXPy6YoNES}m4*gU`8DEpb(^E?$h_=hv^^y?Ketvlq*2RDK3~E;JjwY^{1W<?ABETb&QNbk^9eU@GD@-kjeVNr-uYrR(OE>Nkz07JZEM`aHRAAI+z<Hg?(j`1$$A&mUlj%hAOzA1*In8n;&aoxTbDYmgbp>}eQ7e*zTEDCviUaJA&U;F=(Ngl1P|I%dR-EIQj1`V>?u@tHJ`61tK`Judhtxq5Cw$njcvc3!KbRD|TYZ5CH=S%u)!CrMFF#M(E>LqA6*`Zl%b=K~noa3p^OmICvgO-auIc$OIT{-MSE*pa5mp4x$OiwkNDiaO$zzcSRsx_{IYyZd?jmxQNQ%%E18fVu=vJVt0Uln2$W*AJKVkMrsSH}6tzNH%*&GbMrx{+ufdlx0QCXHdB}8XBS&)<eQtNVEIL$R#)#^^vDDtg1f8JA~S~wVz(;omNb(Ow*xvrfcS;faAxIB5JVqr~R79*3$e7s0o6*qJ<~P;gt}2PwcCPb!y}%(bU4^G{*S0X>_x4_t6MFTz<)gd9XCoJ1#`qmdYpJzfO@@$I;jyhiKLdCoBNyybDP)4wB6xEy@5v8iy0hXFI<@tS}j4nk4ME#Fe7HAdwYg372jhuCkEJc7^Ql4*Jt`Cxbik=!jzEgk^!C_nkJd!0&tX_gR~)(N`*pk^oZsHkL>K$>kgIe_A7u*kzZO#C^!!%GhFLI(TOX%hLL$YdrWhp8Famh)#KgV{cinc1tQC%O-b?K4kDZHaTk#4LcK0D`TJU3~yyjiSCk?wdxw>Od<%{2ME>YozD99hiABzcQ9F5x13TSS9gV5eg~^E-^K&DgGI_`=$@=i9`$t#ioulmAWHtH`WjcnP<D>?iJ>e;Y!zZEfr~h`<0Y4ND2M{2hlNY-2A`S;LAW-5(s@;G`v5m9yj-_^{JZGSP7v~->V1X-`_c?zd~mkQtN>zT|GbrZm)YZLdJ5!JCX0!m1W8TKuRWsX%C2wyUA5ErvRA+4fH;{ibtiKr5lbYR)VU00ltytF%6h9JyYDsbFr2)?C?#c$Rj`5fXu!W8ZhN8V1pKS^?CWERq$Fce6H;{2O|ps19?P{Fz~yltlBT$j3A<Ytf$_aUEmhcK*9?2?9=G?2cRVX9Hi44^1_)8pVVyTjfup`ytv3EbfD{({a}d8m%z!c8pe>;yM^@Qxa4cvcm2zd==e{wK-O89qD~!=A&*D}Y8mSvQFAy;}740iC#$o%a#AXG(>&#z)oax7DbBwC1QkH9HUC12U1$}(vNXc4$YoSu^Y6oy2?C3uQpqKyQtX&yhcjcp7HZ(mzst%mx4A5QXzl`KRy`thh^qnnGn%63ecT;?uj=-tP|0LA}aC3m|3s%>`B3cJ*Dn(aISy)kGU@<0B2?)&SSc<CGFjdY~4$yqkk&KnIHq}K_PaYmVhONv1GX9RE486)&FkSzmXcVh;XLH@}HNS9GoF6Ct`ZZh~;PmT*0oyY653e|e2j@#7?~Dt?EQf^^8*aBd7FV?}1nG*EWzcSff0rz4?_>D(Sz?8YVO6>Wnk+E#`qthb++}mW-vLOuL)m>0-P62kqvSwjJT`go5pZBE9{r;j66wT8N%;|ma=+y;Qj-tLL_zpI(phZ4UVvN&L~ldxg+h<OGg0^<|D$;)V3meu>@Gt?fejm^T%y&EK2NDWB;$tRcR~&vlUo9ytAb&zK3fL!ZIyi39yuo1I&DYUHcEN2(i$`0x(!y><yh#Y`HEA&D<vgNzA1QCZj3c_VQ2OZpyenV=xXLK7NgB-0%Iac+BRj_mdyZUG{1uUzQl0hB|3-eUIpcp=7bI77*$-TKo0|{Bwtg^K{ONN2w@xz`WUt#ZL1fu31y!Y=}jaS!8K;(mw7UQR|&baF*RRe<_DCYP>qKFdW!G@kH_{Z4qg(REQ3P1DEf+r!H|3SHH;~BgkmCYuEGTU+AOPT1^G9eRgJQd5yvl*XJDnJ1m0?C*E}*3J7q3ZT8)y4wL9Iej5gA#N)1REc}L5@Ut#${nL0TuGb3x-axq0J%ZF<iAj?dR9Q3)D&v;AaV>ho7D9vGM&>-1Kk_KzOe{xU?4Gj8aW7Jp{GQ&cdEMFsY7<y|Sa^PfJMC5|LG1iw~n4FtRkb)XsCqxI4pLAWc<GIx6nJ%DGp-jdrRCwj`r^}}Q@$aO|%B3~uA8Yz7*EM97zT^eK;^Tae@ruGO0`bMjJ{c<rA6LM7`zhti*1#{{y}}#CWr0}UqSVMpL3Q35$+lzwOq(PfveAlwUERyWFH<=!qT<`c#gx5#6&7FSlPr51Fbl2}ZUD49fRR*WMBbO4Uu^lSZPVT1Qonck4D)IXcmTR0xD(lT%lFRNRb;|Yu#imH%lwA%${YkY>{*y2OH?g<w3Sjhm1jaIbEq{-N;|b+fd2h$pEnYh;AU%}pMb1wl75p;pSD{6-l%u%H5X+V%rMP7U;dMP8bu=G3eO`k05Gt5X#(6mNORlDYr*6Mdn?f9N8$|^mYGK~RT0vo4dsE57tJF`l3qk(KR(C5$TlW!qRnCoCzh%hzgvHT*^8LSN=nD4M2&zY;=p8?7kWyWMcaox@uL}M$QWIMKd0?^2=ywdij{+5q%{b@2)6iH4Trhm{i!ayc4yNhiMfi7l>5~y%rcgI-)v&FDZ;EAv>#w7Pp0|LIIn%wW>wj3`Q0oTQvD%fig!3^*y7=L$!z;g>BI_JrZkFI{xsUfV|thhE!A2d^2I1;JKtmS1%E*tTN=@2PHqri<CR8&6|UBs)Du)-oTK5F{v0~rOam*&I>Gqv9P2u`j0}5y`w-M~ID`-jq$=$?Q75x*3%@SKZ265(ufRPKvBI{T&1~<sRh}Rg^R-nJW*UbWr82~$mSj${U-%&pDK*?zR!K&ZE<6mba7`&DGSB|3pkd>|mKasn>F)acNujQjHE_<uAag(m6oAzm*t>Ndt>}jBW(m1l3|@%hcz@P!OROJ5W}f%s6_8UlLVdM6HnD(k|3Qv|!3&JwlU8?jUt>M0azoGCDijp&VVW@|*{m36X{E%hSA|r#SmN4WliN@M`7~-WnFGBb9^p>)s>nrwL^Spc$!Y(mQjS}La?J9^jyr@3lN3sFf_VP$2!=Ys_&4+nARu*>3;G_U=CsB_bJ(lI<lo@+Aq)OemIY6KxyGD{L8I~EJp~87ynOZg#p_SGbX^}meYkl0@{;p<jgNYV?K67(`NR7+pFb8ed0{TE%jXwwF5bSlwDM{R=hKJJm!pq=diR0H&{`Si^T*3qpWn#7PW{eF*4O2Ke{uPdhnbA0y?{JsUwpWHDJLog@q0<%;`K-x9<bI;p1_d@ktA^JO_W(TYSRwNWPX53C?lE2na*T-Gnv!O%aWM6Rm9S?iQLE}5z--2rX5UVjzXZ5<m%5ud#tfR4eeB>Bt~`0W(9mddJv|G%v9)UHH-9ZdWz+*{0V0HehS$6UxEqZ1HvrHKFJIhNog`e_EA9hvPE*=V#iG`uU3`s(BEQ62>e3|&Xzw;ls~ihnZ&to$%lwuAAd_eM3{}Kca)P;84(vrT}H&4T_%v$>EAOS;v%WYhe(Umw^(|Tvj}~B{ynzL=v=91KT1f=fUn8WOv$+NzIC;GT(Yk^j_<>Jb8vSr6O-LWre@}YS<{LoqNXy)TsoKt#__|?Mcvo@q42fsize-!j2!@;kG{Tt_wEhcCB9OW5D(a+Ca{~p=e74YEalFLhE%8XY6G++5Yd`b|264Hj58`XI6dG%;4U8dhvQQxXK}LX8@CU=ZU_E!dmcv3x=!`(KUKSbQpw$w?mVq1zwNXxwo&P9v4pjM{UqK7$Rm9Gbn(k2mx_FQNflEKJ5iyUZqrUW>t%V<%#PmC2`JN4x2h9Wjq(C0FjiM{e#7_xb$y6mKRi6@^m>`$tlKK-?c%rh&+!%b_aC1d2*2qsKq7(-o4VQjUcG*M@g}#-qjGbY!cfvIHYKD^J9_?|(Jqfyohp8Z(QBGM+~k$RrDbNX{cJnEwzlnz{RMEK0Ttw~tzlwH-36wk$UXy+*PgMxDq9c=lXH}Hs2n&3kA(n6qKUk)$4D6ah+s)_o>b3+cn6g_1vvRQ1^(Bi#|g$K80efhNSEAf2{rsAWCdH4mV>Nl%#@3anOQvt4!P}cvd)2KJ29USd{vC)Fl%ntf#AlNniTN)6df&DnrflDZxgo1&DD*N{kv9Oktx>`F)GQ{aYD5glr4d5f^x?JEWqG$hegp{qF_|P>m9BY=#gHTUAk5<b$+}mBuViDTOB))n!{UyY~e!WFTsQMB9jD$HCha1(q$l>;LMo=W}uS}+EmPjU~T7qS;JP*mDxNObRx;TTdIG^EoRSsRu_+gOLJGKu&hegX=g&JXWE!Q=&;O-R|&KqX#qDjVcKyNx>tAKJ>zX+2i*s*u0U_>6-t_(v)0JP0S6$O`f&dGzy3{1WNyV0mB~g`^Oo?FslYkO#;y=2ckg`xtV+A`WY@MV!lhP>QqZk|V_7-vS%_9W>$p^btJUfLF=bQB>dwUhtQDwLrlcpW3I@a+wxw2ON*a}uT^f}x`@9~bM&+m?m|tml{`#-~TNA}B=?ptiL5sg2`Lk~;R=MU}4CR_Jl@|au9}j&wG-?-fw3Pa4LWg=*U*5(nmxp>br`$48mO{qL(D66gAv(1c_F$(*iM)U7n^MiozS<VMwksth*2Ui|I3B8JMv1GHA_b#mt`mb}*}5%pp{;&!ZRgR-UvPcZIItL&_00g*z%i{-Qg#6-@L37BuHG2hT#ivx)cmH3&1XsD-95PwvP2lyn&+o)blKGMSG#?>tF9&*wyr|_!-;3)SImo|TnCe2G1J20s#qAJrZ|$60FREmPUpxwI`yz*nd>~bn&v}2E^n=cZ0%Kkw{^9>&MB<y@4qZ#O$FD%2d2C%njEA=Z+XmR_J{6X^<!<9QMQMxI>~oG{+O@maBl`pHCZ5>yLRx@ROiH3SIhKY(b__@qAquoFR6<p#(3r$5jhwu+851v>8(EybH0HO*E`NtW`J$KwC@TYrRV@^F(ioaS8LW69b>`<f6Z!Ey82yDVD8OhS5X8hH&>os#E6sim=9rNa-1_xX*8H;`2yf9IWwP8?GENTtd-S?8M5qloVxKp{ylGps|{%6NJN|7qsZ@QeiK`3qLKN2?&#BD?#y=nda^GAYZ>YQ&0{9SZkJr~_{-U$^wYq7usIXvw;DAVrNU!F-S76%$!SkJBXzoa%<Z&i%&lWgO>dlJuKwo9O}a;&_M~)j-<dbnDxB^EVyk*OAb>9{Wz9;==%*6q(}q4~SCpqp=3N4)yo${u{}xL>xU2d1XZQRGu<bB1>$j54a=DL&tAcxbp}>YbMpW0BmLyTys!bBiHVg4o1h<m_4PvNy;#}&HR6$uR9L~t($F`+9A4=*MY{fqSk9i@7<t(TuA?YW&s$AjSjN()b@PxChIjr2u_4sYtrmYlbKl7F}8R*oNbN5iSaLaQcTlyk@Zz+vPnK&;kwZn2>5a|j68+A<%C%|uNXE&IzK4w^5Fjaylo?l1SHE{AcR(qAyt#_DDZWylEwZxhuTn)H4Z7-MUqADX~y)Z7p@td?16~}o=fQ=;}9&(i2>YTMQ{sLY4x8lm5?ysSd7WREKWf?D6)Room7vI|Nrqxk<mWL?CIC1*R0*DHMv|z&-QHXuub7b$OjSXjyYn+$t?3qO#yN2;EgFaRUXcG6w(KxMlA)8*gOG_7>QjU%+<qOfdGGcgW5W{+<OYW>Z&a(zsJdCEw)uvvzqFpX`p%P?w4=bqWjy#OtPAEOD^g(`(C_ctZf8kV7&s7jiN7u>dCW^m)vvH`($wZlCGP}<>0Qe3RVZ{KTYmNbuXpE{3@eNgIL*_)Z8jS&>=cb1V_m03N{8>shUV~-c^kW-itQlEW9EwV)q16wim>HJH4O*t)&RjOCnS2>|`LarHh+aKd#x~nA=Rv76N|Ym=Q`dQL=8O!rYqhVLQOn&wOGZHh9ZbKS<mDNc+H*MS?m7s~OJ&RpSy?1^@Gu_cfg3?%e3z|Y@{L<T&c1)(=1{c>IKW`~FsQUxg#AGAZ{i~!cocsSV^KsII~WTIb}HQ(F~KXT8J4^))*7KBka^fVO6HwgIA#<?`W8v&)5kb=$%Neh4Bn*U>g1+tOBdZV0GA~l1=y}(amug3&`$sH91kZ%-d4ErqVed+HaH#c;Cc2iG&$uwj<5=9vv#icM~UnIAE8GYRR')
_load_module('montecarlo',
    'c-rkf{d3zkmcQ$-z_Bw|GNDyD-R3UZYNw8)?D-~6Jht2Jj!vV{5+t#vNS355t3Lnl_dWm+ASpY&_I|s}HW5kS;o;$Z;{oe=-bIn!L^p8~msLC$%dC*|sH}$KJWDGnPNO2pM0O_&QLUv|$VwKQIOWFkbrh%lUhlf~MW(AbmEvX_CyP?#QM!mqu`HsEEX7VHiMZL*zoFQz<M~>|@D)2`>0I`1wv|{$FkqI6GRby`lvr=mMIixLwiJbo0NtpHv$X7s>oxS=WQ%PgMGn|!n|xcrIEe3Voh7oD!xR&_5ph~&BHeECy@-k;+Lr<l6Y?%fwh{Ko00RrQ*u~YFTZ&Cot;<l9nTUGDHbpEVv6MTFmjI&Sn9(i#T>=s*pjtpDB3zWhNMfCB3q>sghqFc`OCSr=QUH}cGwu5M{<C-~J_Fo&w4ldfuP5No4UB}KCHx+VpT{3Q%uY`(#0#<6CKdeSAB!Vcj(Gx50`US~RN@=)?d$IX>MrkOTB-gcKs&E{%KO|uQa!l~yj&oi$`}@gkfrVn>GJ$~_Gv8W&xoF`PcHusUG9nkx@VGFo&5cBJbtHJ0f+e9FC-iS;ruDLn+*_?_>JcIk_Rja)Y0Ft0q_OTFO8R3vIqqrn~SJ2Z*WG@Jg)Xa_}8DVPd?1f&Q1xj@paIEa(ZzU^0*obys-e#9}CL(<2wW5UgSvxgwzCh>W_c&^Tk`>zF*`V`6}r3uA)s2R9+zq<S<v5B8(V{G^>aUR|yDZA{Iro8zKb?78kLS6|fEbm+ex6Xb-tqFB>jp46tPps*X!&l;C`t{j9c15TJRF`9rrY=W9ulRRV=z$t0qbl0?b~1Q*%9-}5}Lw=A-an9Y{kYFo(JOvIZ!D=GjCb7E2LahpX{Me`&oQC?Id^C|>2Ad^L}r#>iQEk&B^S4x?{|MG=`*avZ2#w!i&z0zT)^j0-d8c8*o(JW^&1rA!tR3a<RG@)joFP1Ur4el9dy4P6>ngynDKEA#@JG}ySo_Ne1%+g*c)brJkZ?As5e1CE}o-zN|pK5mW!k)z>p2KI@9=T?A_VGW*r`KnnK6=w$@7>uIjQsXTe8%B@?|pnP7ufhmWdCAA;}mg}uC_^3;M2wU@*4mB2w$TFe|^YSDL()wekJ|`H0&;3$Yf8f_tWJi@g1^exsG7PQN^Ny%Hla`E>QHSa0|(rEv`h8Ww+%JV8!V|=0H_sAp`>JG%vEU1YPo)I2c|4mqja3^`Pa!3ZPDzL-PXIJ&88}4Bi0jO$gvX-GX!+5$l&)WXg4haFb0|0)u2iE|(xzfIGn={sG~x03I|%o~GFWG%{ddpNbeP3@{`apG4BEsoN1Y<jK!L?Z>Ff0kL?sMy!f#yIS`F&Z&$E5j7%WXk=`@E$%>ADwqLC3-$oA9*3_717#s11V!c!@hs!tKzx8t&OV%7|8w^C$9KRNv$y}e9^>-9`fe~A4CudJ57uP{YdJ%O58pf(c7}xU%$LjY)%fzKPiL3<b0JGv++}f5w>dqz8tc!95Pv!U^o|Df?Lk7(0$jgBI6=>Jo_#oZJN|$m9*C!HI78u`HQ0i59w8q(&CNj2=Tj={w)ITh4v2=`7WI;``%Gi#@z_H?Kl(HN7&h$nelS|g2SxFlOh?znRt7zKCEfv}4GC9Jjwi@IQXb_QxFBK+wzR0g+*kXdK>y|&bYIZou7TB1$wmvBwau)3HvTNdqJlP{p+954&!`J=(i=&B25=SVNPY#-j}R!>+7x6CnD6B`N8(#iE|`wc2ACKenmIZ^ePL7sdt@N$3lu_zzKBuU>rr8(&j|c8u(7hxsf>65-n;?V3Fd&J4Kmi(l;Bz1f}R+nY#}SM3ZwUc?ocd~4DcL@<NknN;%M!+II#PcUN7X5IKeMvvIJ75t0CBqK1_d+ZTf#_RiA-vM9CYXM=1VVRNFiOPXw$wGzIH|9^cUD<|GRNhY&`DfoMPi-UnoZ(0+l4x^EE4zyOMug5Kin#mLNDpm!UK??*7w(6$J`2w+Q7L~6NB5+6}URDzyqwaJuEwTbS1L^8<&#MEli8dY10&ar@C{Vg}}6Ph%W>WNuc=H?*C%Czxoay|>0OqUDuEAduV(Gh+D2HIp<?P1qrgzQq2%n6dYvhP4a0Rh4R)sKK;&Zj8J*Aa6RIG=xkzrle9GGoI4L=?L^9c}=hW_tp>>29y60#VgVA`SNUY1EKlDXIV%r)!Hi%AULADHo{4)x2={*GgR4EQKzwj|i~96Ze2x;L$_Di~q#p)Lw*(0<)xI$76Z)CU7x~SDQ$+04$PhMZAmL06kwI9S4KsfOI1M{cV5H1*T&jiAKo4MOmQnTC*~+z`8?}@e@RVa$FQy;V->ydYhu_Yir-3crdenM7PP({z~DWpI+s1ZdCplooTT2;3uFy+=BfA0-{%~yap%iuA-a1(T*uu=90A&c>(mglyafp@tZ=TTRPi=(lw0-ul|jpKoB;BIn1jGOd}+FG(`o5Hqi$)8G-YUE-z@q{RrCyTEZNIt6|Mp4YST}*=y5^zz=COXovs!K`pyLg$3AVusK#tLrx|K->A6>6n+3I<Od)f{PUF^(`Y9{83u}velI{pjwYB{bW>)@wgPxJS(X62_fb+xYL8w3ydZCrf+fr^NO5+hGAIOqfSG{fch0mmOAUyiW{pWA&yGx>09I=>=>PlcknF1ZiFS&9vXJSZZ&t43W%WF?fdMu!um%bgdcv*9sx)LnV*N?p8G9*!N75;s=lI2lXFFx3lSIn|Bb*c%mC{9=C<-Z+RZ)J586qogVG6gk)GpA28bVOoe+R#+cq7s4y{B&|p|ed?-VQAfgS&mjVUgi_0D(FIg?4JvJ<K3hSM$NJb=SvYQ?)*<qjH8HTOZ<b2I{j~w?2?88hv1YwmA|bzk4RxXVbX+tn`$AwkM~iZ{>I79Yr)P4B&lPMMc#;w#HxqFSF$ml&qk@eVrBYZ=h|dtA+zX2<WJL)TG_8Y&fBT0o_<{We~<3VI;HA5b@27-gM#JwQ%tI(6Yg&=AtPwMXOaISCmL$uQ*C)Ddtm~{4&qW?hik|I)93QYWDtlD1K(yJ%4rjB^^#faUK|)8WTP+!Zq09I9(!53yA?ymQtjhD!Sq%z5voGLNY@mYj@EbfpvYOk3WFigFq|YiQz*!!;~jE@DvjOPuCuf_TFU59zIDu`UBXL(%obz6F;V0(NN`#LNQ-LB;sbK2)d(~2pVWbP$KwqMp2s&UHinuGki&)`pC!pv@GPWBk!FTDBpqdwIjk%BgdQtFBz#mi(J1%=Yfn<=}$aLB!4_Pr!3aHlk2fJ4Qj0fow2!G`0~zfJH=?>*RAve)p*8=U?d(Ol#3}K2iI-~LxT`)H<W4f31sl7FxCSg%KWA0Xg>G^tM;2LveH+rgO&z-x)BJ~!3J6*b~FgZqT1(jgvKgxwB)mmt+6p(HG&10AnC?GjXz$`PCuMnU3pV-q~D%g0Ug;P0BS*VB$nygkHJb&gj)JR&4?I`Dq>HdS>G(l)HKl(o5WLXX-&|gNXwsQurR&>a(Z$RxD6GF8;#$MPd}V}95>nmr5o+^#(<(plFczj0a`S8?n5>w_2x~d{RIeR8u<bJm@Q!TF=Z%xtBVs5^g&%SHJm0B3u<6UybG027GoSXM+$FT;;L1iXbSJ9I3=HZspzX(dx6%@<bSYO{Q*zLHiDtCdZDsgp|&=dcb<mUf0nTcE$b30bK<n`)l{HSRz<eWNjmTP^!sM-P_QOSnx$G!sNsbFZgBL!7>@3v+1HDL>!|W$8Xl<z9GSHoO1~Z=2pX9Lkcp8&pdZ7c0h2jR&_a)_yuN`IqW-Z}rW;5qa`&Sg6O_JLaCkRuwWRgXO_8}LN>f6-?P_V@T+qWU0MO5LM~uIu+gFy;p?M69rL5*_+{8k!*LG8M(tF97xCSU^Kd1bwh)nixK@r%klsWG(k(Wde5wYe(5G6em$r*tsX$-8Xn`_0O#2?fR$Y!g9;^B5DrFOdd0I#>(YxP4NY;mo<Qt=1G6`+7;k2Xq~{60M85cW6K+oefiPhHMM?e&zJJE+<$h(W{8uFdrWu!>&<Y+6X#7~xvQY6JeLfYcVeuq=4tTJU-(Wyakofz2ajEsb?NI@T64);q{b89R8jmGP3@2kly5-WeREG^+spqM<2VG#dI_O>M#?nL6BHc5v1ZR7b^py%)cq8NkI3(QOWE_dKi}a@0=-dV^a+p{S%Vb{y(Z`@^C3b3^UaB22xXJL6c@uPImio+0~|-H0i<P`<75NNX_EbENv4P<8|h9F;UAJDPp`q!odcnhNS|PMYIL%~bm!BmE<Eyp56l5Vo9*k^T`HKWC(WgvNl6^bZ$@nnOnJV`$0HsQy{^R_1~xPg6JMx@K*sHR*Pzxiae9o;C~I9wtO}dXWQguumO?I-T&f<CZ#|koI<Kcn)m;!TG2QN*oBd4t67Wwi*~#8+9?=$o#5%fc%WK42_H&A)ZZ17-@-cMpIGVs3|3;2fm~pI%Fd|L2eyIV?^4aEe(VI05y>E7fbOGtt6-|&_Hns3P|;pnEm6OAAV!t<4(#w0SC3?fJQZRAE2lt(OmkTKr`W)p0%n_IzlIxqW4%x6}HkvMtN}FH!#VrvveLWWXikuMLgF<Sb&o$n}Oe_7guVR@n?$2sQf9#VjCJBi%-y_0PT+H@jNQaBeg3Itrk*k6z*YOF#s>HK16Ra+S~HDsNlQk%y^@ujLV%=Sy&>YJFeu~5G3$az-`IpqTWxWrKkM_Lh^rONsX$_mdr8P60P532>;b)icAnuyk(g-{SM2t>7$nl*3ARDf`xYN6bwT#5^_hgrMsO%J5@{X0eU>n9vVHqK3D7a^)z_&YS9F4Y>gKxSl*8x&rdEcxF*H?cH}5qg2mLdfS*L)lwS1Q>{IP%0BwEl+gCY-KzV4k0kj%3^k(A?2DT5W<$0v8=V69cj>r7D4z-zk>}e})hwl`5)KEh!4-uF|SgS(~l{?e`g5XJ}fzc<Mcw)$0i>>lfj;$>_7<n>}CuSj_vD4RXue8e3K8RK>O`qY5T?M05-bHb;uWQLLDQ=Vr2?D$Te*UYK=L5l5tD-lo(=5PT^|cIx|Am3&p;{~(!Jt3S^1UDEeiQHg$*D?5X`z~d>5hS|8lP2?3d?-JVTX_XJig1SSry&T7_bVXx;c!NCEHC}jyTLyX#;qKpydeby?Re=(?qM)5;WGxTY?Kwx%mq6`U}a*NRPt#x}dIP$jO1W=uZ1P+sbmUIc~NXQ2`0D1&}_l(?K>D+x?nZE)$*u6x>O7<f(~|(uBGp5|{Piutgn?<EaHIFzhnzSJ{lp{CwNHX?4XBU_#{*ECt3N*)Hfu>D~{9oofI@;xrU=BIfg{cN(SCRZ|CRw01!!1Rz&O;!Ft{fG5AR=ep_2@4yT$u1&2I?4-8syHhjE54VPR-uJg%49)Mn19e3Y<aC%P*YyC`9jWbu-vDN@DvTFWc>h(tBu4~&;T6aOXKntJJvv=$jhh&ZJMNIucDGMy^P!GDLQ&#wy4qDgT*yOnL~m!<kxV9#eJj-qKJuOOO?mH1<bcXEDuo`==zYBl-KUD80;4o1bF4Rmsq{?s(RqslT|ni~5Hq&L)WzNgw)!!Kpw9c{I?Cl_Fl~TfAL4lsU<?`{GHFVgbOi;0$!xrj187gR7q3HddzE3MO<|U-0>T~c>24W2vzK>4K;nzUCqLQfpg~}26^KX-6^3f0=<$1!tyZ|lR+lu;1g7MwF&L~-L1c8f0tTZ_rJxaGmB`h#TDlW?sZA2p>OrG98RDn}!}-Q2PCP83^$Awsxh-ACOqX!#RqVnW{nY1mGB321lySA<f;aH>Abs%UNsR|hB~A@hl+#wM^DM36bSoPUYI%$Pp^-H^3p5gO%T8n!^*N-yI|qS&npo`~TxdKZ<gLX+-lTy_2=RiTt>w*fVk=xH0@T?|t?ZJP_5n%vNGoe(2x~8W>fcODwp{Tx|1}VAaNR+4T?YITbh(F0dtuQm1Y1eOH6-L<(XTm`2kh2Vsw^RBE7E9@!NL@UOlXHPT19aRIOB$<h<c_@=7`TRC|IT@72+vf4MT@s2y`^Bwow8u<R()w9tVjW+TlTvsMwo=Vsbh^<;d;mLCWPap2rZ<?!6&sv)T{yFm&xY;ozxaQC};0Ua}x)_Eiepw6~RfN1ykm^81M~okc>8n^DR=MbVwuCLwgR`!whn@X9@rf%^q!99F)n4+;(KQ{zjOp}-0q0`+K9xxdZPYxHZ@aWjIbat+-^`bX&4zmfgW_KWRFjt<XwWIwc_WO4+H%@$}xe}_gaM*2snr!`Xlnv6=ZO~1s~;8QnT5~sWiHaK<dz|?U!LU-HUc005U<_4S&VJjE$wikbJQ+q9M1TmU;`i0so##2`Mlb*Z!ME0G(WYU|u*0EK>*16fsNRn&7fb8}4z%QU;uR;IK8>=$2&J#Y<ed4%Z9nf60c>pm6;(UA|{vfsnv8N$6C-7t-=#0*Sg~#vgltP1(lo2U5)hzpxhS92!a`8+<d%J@+a{q`c&wKgtoiw&zXWuom;m4+t2O>tO)O{?MK60xIu>CZc4B6S7^2x;s{tg8=Ty!2$mlf7K0Zd4n6|k&<V8PO9k!b^GR9s+HRA7#iU0az;(5Su*8EYFfWRN%ol#V*qpr2s{Q==1#=sqq-$AMLgTq!Dum!o=m^>^ZiMhnKdSLYm%5$ZPRnn1+70T;+>9@fzRFG?8bbfCMl?}l3zN9+v$sE-p_Z;#SeiQRx+OmJ#SD#-|dI9i>!5}+Q@?5AKq?SSf!^~Q+}!t&j;i^mH72%NKe!LVYVs;VlgVOJYFSo<0%_cKm?+PLZL4!GQi??r^$2|UxkSq&TcTjdoWtOzCmc+|SA?2>?<wTrhe9m_-5zZA!=?SY}|f=S{!oBk+Uu3+u(34qes;aY8CD<!e&3~@bgBW4CH3YL+o-INaxyK=Duc^MME#MebrDjMIr#iG&35)LgFg)0wwJK~SY114^aDmP)h_(9=r+88Zvx8av|p2;-O&)P)Ueig`s)<~vr9M6R_>v~YL)25w|yu{|SdYLc@{(}Z%=d(-;{oFzaJ~YwM@L5<bl+3^;@ue`L;K1r*L7)hawCTV}p;@7Wb4+(=t%%(>Y_@M7;~iQH^<-D;nD0<i?b!}^@OS9W)N0o_58P-7WVZvMuf(m)D}8uRWzof5Eb(kBxb#JqWA#vkNBdWataJCQj7*&|jXcv|>$zBX(fSVU1<^4E``zGnKk0Eda(JHSU2gRW5jtNkE@?gSx`uR%*E4{S6tV=?0)>}sIe1*~egvMsEzPb1#M8>0bKX#&dx7^VZzVC<A*-woC7G0#I))QqK;CO*I!qlz@0q+t#|fh}V{IJsQ6R3Bz_6AoC?05ZtAOHB*BP29qmkNR7m#R!0rQ43rE-&3dq3sMAH4fQsAKDos?-?C)oAUfwYzwzA0BB@o6fjqQ>rf1O7o(178(|<;F}|E;+4L30~7M0*)PTh#H=tD8KG}q>7sW$%z8^Zz9LGh3{*58_lr57fcJ3hvMul|(ta6NnxHq^1+?rdnkjr@>BeVuavtnK{koBiPk}$!u|_jz!+N2Y<AwMOA8M5{cL!q*>plTPb5qd2ABoN*;O-$Im?YW{#o0QVdlEd5rGZt=mrb~Cl49vOOKHF&#^OQY{f#)5uZLlOuzVEfZ}D{TLplr}`J{U&yaq&bi_Am!f%gVDUPWS)ECpU|g5x9m3FwJLv)WE7Rzj6=MErp@3`@CFX{{1<o~mQm^tD_eD`<J}9bxEV7b7Ctal)-QX4{UPBv_{=V~|@(33X!%pBvrYZT|B{H_keeruNrUJ7D9jjpjZLD{$JD2^t%djVz09i2woztf?PWo;)XO?D~hM25OvjrEM)35%>BwQ%;MzX>X(|enNCmQE?adyf3NEb|aNV>m8=#uvw?Ut7zaLT9)M`2dIssS^Y*o<1=v=UEfJIZ{!pL`8<WdZqkoam`3FfKnm%ahtP8TkFiAJr3poNXT1rOR>*<Lxg>LnWYV3EojMMfr}~0>pnd^D+}|6T`b3Wi059lYH-PqNKO6lH5(IkUrG|dUTJVWD%<ZMgKGUGh`XEI#&6U^EHLL+ZVrRy;Y9c%%l;&$kNgDxkbS*k=_Oo`ASOCCT@D-`tdM~}3YhD;{>Ed_*y7S^Y`uoj*FTjZQ=-X{?%54Fo(Y;m+ylChiXoaA$Q*17YU_Z-vO?+ZyQXfj`mO|W1)y%Q6Hu9~M1|DEhV*cRL<XmDY8j`L-EWpeopQOG%!oLG2%=VeN;dh-4ziTx-2T_KWcS@$4VBU0sdD8|HD=2Xr$a!?n-@t=xe!Hp`^sTHw*DbQ;=-A}u?*fSVj~lsp@|~SP#*s{<>7TM6FMuK9JFw#z6_mZ+&nMSo2zEX|+;cs?pzDnY3E!))H=+tYk0ZIT5mu>r`@E0x4wM4+0J*3lui5sAo01HebBI$8K>4!!l?)`j*6RQy`#Pp(C}#R!&{bdKTFZ6A>AttgK!NxF`c|CjYrs0l+3q=2%3%qN3x<KWCBP_<@X&GmuyJdOIfPxmdxI&d!|DSZJv{STv%k5uNjY*R#=?ptyl&(O*j&gIJg+R5s%CV|@fwvfp=MF{@GZmwt3~OWC-gEf{8iWVM0oMnUdI6j9&|QkqkL^mwp8ItLA#Gf<k;F_E#AhL?wj}bse7w*N}2|Q9*gZ9u%gXL&N<+f40QVd5CKcmARbBfHO6kg7!QFP{8D*exwWVf?aGi1XA=XC2`$$2pg>z`3Mw-j>h5UxtbDS!Aq4~@kP2!i5`Ym}nhaVKhp2S3(?0J|pw#}mL05BRs_yoDZ&AC)hO{Cf40^HSJ1b^tfU4PP@rX+9{mIAKhw)E*x0LUx8=Y$N?6Dm-RnxU)MKf%R3<U}#F(eA6YI<n)D=3n{!+mwOqjl~VuRs8xR6)`75dzGeOqBoX0Hg%T)39o1!U3b&PAolOxuD(i;{p+<GQ4X~;*YBh#RK97gH3()7Rdb#p5qqQnQq?iQe^=1bymt$)U!|u<dpA6g9uLD0;!Y`U6CmhP@3@03S_9NQkR+<&4o8`vV2C%N*24QSd`W+qXaCc8@3cW3>vTd#9IaV<}lD4(Jfx`rK)rcbo;Um8ai4mR3ZCD<svZ3#RQs4dPFJRse{G$G3TSB66S}2n0q_pI#yRZq6?=kiJ@zZKrOi{hC+T;GQ>Me?|~NoQ8~3LACx4f>bflzieC(`GED1y1FBd9;)!gQmv`m~cB<YN8JJms`2+RqHr0W*IcbKY*cIHZ0w;rts`}33`7PyTCR{q5PN^@Ie)Fs`C5KP+eQIavxbIVQN;8|$H1lb!S;Z5@FhFB)xJOy%caH;IU}=@J{=e@3eYzj@-3|x=0Sv4@%2e4M8g;oq-8H?xL%(6r0E;Yhx;sjphH=#g-GF)nw*B^NOf2Q35pJ@o$~HnSR@yT<;WqkOzFo$$SJny<uTd6nGZ+B7l~fYNmzb~zlF`5DDRFTGj_X_nn>UoPee*C1^i5Ro<(3i|93Nek(vJ9&=mwKFc-;@)OSYs7ElH)KP&Gn@T9$wcGdnD#9-W~f(1}|5PDQ%v$JI+btkz2H6{WCAkHn4bp#tj)KTH6+yWu!|$oSR`w|Q<F0z)2dNZvo*@<j7J;@Nyj*ozzmY_G`cA${SI$lS<#;0QA%CAt(1UbRcYtmdo*OjV*KtMr`&<v>>@;ZO9X+YFnXncZDHiQEV9RP7HVN}anARehhpRCVse6qm|DlNS2`n%MX-j?}XoN9_0nf~sc|!7m8+Q5&jKOr;CE<3ZdaXvC3S%J7eRe^F7zQDQFNRmzYHKb7|a_~qznkY9CiJUFVdBXn-c9UjzU-FTIQk*)MuKu*!CaExK0Hp5UdDyR`SI3-^<3~G6kCwNczw$dRZ-UFR&`7WlcBRdJPD9C@LZ--}1ZURu$;5dK^C%KZ2H=G!i1RAbMtZ5%%joYP2w4+aBeY<bEu(tFt_>BwYUCz~IjxZT@`EfMACHIu$RF#HB|Cg_gv+hz(I7*ImZK)JkV-XdKX;z>EOB`br>r&cWtxri2wO$@1>pTI5PxgOh3hdN*EDUnlxugzweHjBHw7zC5gKLNjNKtvifavV5$tIH@qtn0Bke^lRm(9%HP9JiN+%yzerlbn=Seo`)Ue&>YsMyD}$2*zxP6oStbhKU_t5QdY@+wz{$R^G>l!22+$FCe8Q3FOx2xe&?i0?UJ$M12^@Kr0KbL3VZ>H=pDvut!1H)@nnIa8RvM(TUd7mTrHiEhf7>H!gDRuDu@Alx<~IRB^<^a|IfPFO8u8Lv`R{zwR;ZkgZu6MYVYXCH*(A1Wf9XL1>e7c=ezV@JuVpOjVktIyCv0o+>P{{zCv+Gc8d7{7G+`I^2pZ81Lh2m0B+Sao5<q?#uXqscE+)l(bj`x!aD_oR#&S4$1whhjqC@vGB|3f48`d&6yCVA<6&4{25ntH7qjaPvzwgBQXlJi&qBk(<^;S(5IKG_ylJnNx<H?dj&?-T~$Um;9#m4|QwyBR(98S($@6+5oM9vip|Z)=XN@#4&xg?ep8l&$+0~5re3N1;qfoakY>-UD<X0kSPYQF}5#-1MKa`)};XVyidkQ>ge=-l-~M5Q*Y79g}UATP&?2z#XW5dpn@Sages@lyYE_>X5gOrt&eiSa-cZ)1*}7{4<>kdF7WsN03al)2L')
_load_module('report',
    'c-qx{U31&Wme@Og1%fH>05%1alw@1V@K$7r@@TIut1Qh<ZP6?&2!bTWB)|)R`WQu3`<mx$RenK!L*A43{D}KYaz45n-2f;`o~djyyH_TF?$h0;PoJ+oecHC|i}WVSF48zDtmt-?W`);kT`baKac6}=lB9)|1$hx=aUNOIc(%@>+=>&cn8&#lCD(D5Cd&va?^xf0MHElcA9HKGP9}?JVja)3bQ!Ogtt^_ZbEsIPR$c@dmd@elBA!H6ybNaWDaaygk_9)3brTnJYZ(+P>_t3=)}Z}h;#pVops=7>=u|7PZqn>qkfqQR!dkAwxfMVQ^T--U1#}o1OBdEW%A!Mh%cHZBD4IaAyH#Z6@$b;dX_{F<Yn7$HMPUKY+^Z~rIsjuHBvxRJv-Bp9vbGgKYg*T4@ilaP5@%4=3e%*>pviP<#fZhLV7!2@vlQ_KT}y%jid!1O3oZfO#|{?JZGq^ygE!FvAmUeQ5x%yP^>Q3#IZg@;(26E8b~c#ONTK#L2%%Biwp&v`y5;-Rbpey*`+#5?I87#WAx-jDOT3FyE<Fi~AY24F&XM?}Ua7+6xLf5<59Zaek7hI5Z7Apg6r9`KTGFqE601A>g+*42LVkzAuI>nDEBR^#hzJPOYQmk?fE01~4e%g}p01PdG|k|9fphjLxIO=vhCz{LTyeE3Ze`gEpl2Xo!b|zpn=BVzm@ZNU^UH_#$M~$3Sr_p_ejY5>ZR;!v=TY9aE{YZx^W^6+$io1r3VMHB{WOR5kXK$Vfs~>!$QCJ9`E=ZB{a|(993HeTKc1Zo{9paE^R~sme}>;y-|FsqySuw>>#eunIz9U!ir_C<pzFP9Tl?PrKEMjB>3Xr)VNx%$Xt9801^>?r5LOvd6fO^-WNQJK&#g4!msq8B^=0t!<JqNXMLx-vdfwhHHg&MyI=MK*H*Y&Qf~(4+vnq?OjVrrcZC>m2^ZC^!)W2_8@Sk18#Uio~tzM_iFM``Rhv)8oTNVhv;q$I|UPQAfndonTilT-7;yPHY5oWj7ZauVGXXk%~_Us?Jr@e#Sw|48pm$MUkG1wox9lW<&t=1%(T7F*KEh5LYcK%|Wr%7~3z<_|gEW8M^V3~XC6;iyzU8km)dwP>q4DA78+U2J_xQ^g+<F_f$f`?dxFNBaGk8`Az32vj@BlMUBdAPNbi(nir%#wskz2Gf2(p0k6_}!CB@_cwWBD18Js9Hy($t<E}2t{!!8V4c^z}#uyk(+wWpLl4^-|imyMorGL7%A#1TSwX_eCuuKDScbSNpurWiaC7mz)Gx<1@Lb*RQqNQ+}*A=y|Ksx@ZOgH={=IF!Tg*>upCbU>$+|Eht|}-zdmexo#_KIYgmvwf9yXgQbGQ&Tdnh>fBI)yDxK5b(cY2W!j;S1&AYrh`Y?bd|C5p`4lummqoj{`bX)YwIxC_jucU9$-64p=j2>u`%f}hW{8jl#^4wpBht?S7Js==h<Pm*>l^U!Uh5CYRK_@;9&VM<yfa4WIY;go%hEyJ(96P#=LO)+GmqB)Cw=H`B&ufz0;-%&M_2MkIUICwqfj(U<bSXalgEb3Qw%gX=!3&>DV!;o=O4I`YH>jN;-$l-f6}LkQSGiA$fds}{!r%Y(->mVSb$oI81Q?s^FM}kWri;lIAUVjn$(muDfuzc=L4<+;1r8V_Tk1~ZXfg4D^G{<2aEdQbd4d@YP%8qOi3!RT=qrozOEhVMbOT&An+A&o);Ni#QAX<Mba59aGemXxEq?+qIda)Es`E*_w3=SRZ$V&vBDrR8M)wrFTJIFlW+-aL6a)=lwT~tcq!_*bKqFS=xn9BOHrA;1xUrh*3RY?AVy)H<viRHw?LWZpN3#spGnCI}Q2};DyqN5)X<htE1sf|Ho#k@%{x;QLhW?ZZ_UPA(e|T?QbUQm2`|!Vmj-^rPMV5|(af}=z4&epytO}eBWJt8k77g&_C@T;hcTWWh8fy|vQYK&Z^C>mKIxEr{Dk3zxBv}LTgOZVft!0@Xp8`%}hkzsNwFOwhzknyn6x9@OfH(RxBn}Fl3^WB`n^`VYF_51QNmdYWixhO%zEvu~^C+Ip3-b%AsV>VIsmIYn7J<Q(kQSG($7ouBl!|Alsr0!83D0#~s_`Vw=T30jw(d$fg<|jv5JcMo>1$WC#NgJ;qr&In4*%oIFL$Vi(f4KWTblV(CCO2|t77>II9NUe6)UC1kzud!$0C{*_Gm;9uH!t0IdPaf$*QQ|_$$&;9c-*`<FqcKWLC`k9W^jA*PuYX^S6~QF4(kk*uwKZfpRw&=9Uwaa0nLtp6hO^Uk*_~IDx;V24lY%e@$Nevn>Fi;Xo)Oqx#kZHsO;#$NHxuCRXVU)KDf2U#A@3ILPDNPl9FS&`+8-8Z7*KsMCY}<<pgQ9u>9~Pc15I^<jRmK3^Su^x>OrLAwzZ^FI%yg+L46XWh=3Ob@|o#eoH<fOwz_txawW4EN)T2t?Bl)jfbPu@)&PNMo|Zf^iDU2&xRswUBpuX!sL;;#nK;0u)FKgOP@hlj+btIl3CyBYKsRdqW=wc7Dqc%NKGofkiI-aa7zyQR2WN=(MRJ=-7K$W&b!hzB>DS4thNeB<q8!e|mO)^by|#i`6{ncf4K?$nOS84`K2UK_hdjK-#kXv$JD=aDGC(2K0?$Cz?*<FpiS&j?e@jpq-14N9R}m$Iq9S_Q)+YY5LEpLn>cf9ew#QxROF_B3U^@g;!62S%Tnqm%qHf{N>B((ec1P`tW5iI59+drHM~R=UbX+0!Opf1{METFy>2;)^%>(*NEMHuq&Xk;a|aumo1OV#g+osi@`J}x@CIAwMP?GF17|*076)#Bl>q9D-vJ`<@E3G^YpiQz4oyk#Ve2r3s6s@DFD>-_9Q4F)#C)646yv|M!1`Bsy9%+f)={oyRrpcUulF-2-jiZQacCg7(Kq&L`hhba$N7sIpZFHP1i8JKmedSP8vHzE5F(yZ01S*p`KSdf+%?dodj8OXt$d?My*1}oD4}5)+*Rdt|<@Wr2|wzk{USXa41Nc`#bWM!L8%+U)OqRb-m6$11N>CcviAY!bb~S2)kS8pb(6GQ!ug*!U1vCx7Vu`aK|u0@r8?PoZf;m<_AeQ2b?)TwQcA?&xK_HXzT;UO_8ss3B#-|F6r>-ce|eGG<tgql-m9xxJ%cCse`~*AxBt&m4YNMqE#+z*GU`}FpV!^CW9iJ`)Cxin)9DYU;`7yf2w`K|MJx$E&yhhgKAW)SBq#!H3jxZ6$sYvX}UD+>n5mxGQ^mlPMbTjQ5kCjwn3vSrR6Cp_&bCjOKIQe6b|R8`J;RcR)7;FLK&59>jhJ2zDZ_M(|tqX>kGY4h^RdBL8*cA<&Z64l{`Je&S)syinOHYC9ff%Sq8C)uA@cULO&-!>3Bf*!;<CZg^wJTCtKm>8cOowfbXgWSAD0Z;KR2VJ!!Ot3$%IdLvytXeokGGjbFq6t5Vq2raDkKPqQMLIF9H)!+2#~yRKQD-}g13I8+bj1DBX1`ylJh0l86*^Nh=Tm<_ulLIepKtT}>4;6408>~`@{5<THqJ}{bxBLR1j-UzU9BETY+nvldbGXT#mx1kue{(HP~u-!IKhbs^c6Om?&y_P^eEfO_eSpWw_C{9)$y~EK{uXdpF?mlobM-G2SbQt*CYpVyfkk8S-EkzrEH64H0E#JkCM#*{!=3Nmv)h=r)@i;AtbjgH-z&4Q#V*~q+O;O=;hJ_B$$GWJ0gXvFB$#zAFK=9YrPgX|>5Gh7WSaX3QpspR!yS5^Smx$g@&()QTaR62Y6lsgneObxWE_e-hyf?iXb5TC!zH(IpB}?}#)<K4sfsNVUefH`qZjs!CqqRGIu#s@5_SeL@zlKSbtmDw@zIbp+-HvI8Pw^C1v~Bm1)u^@ciW))a!8muW-Fg$M<{b!{G1LQ0LzmQofgU(94yQx?kndgYNXNiEy3`T*4C<9mxJ)8EW1!DN7h#TqzO6*)H9YWC*>!fW<fGUQ5WKBTA8wcfLv8Z8@zkB2|J9hA80ZXaSmwZB##vnxX9?l#dK<+r(hAYe;|4IqhvJcBCy&5$8UUKCQtD<yoEBgR-L}QQ-W<UAhY2DQ{wRIT{^4LR*d4#Kg(})D^)5lQJ;5!oYnq%_ttJtG4A;1R%g@y%*1;lbjZqbCNtL?e@zK@s&;BnLx<R+UUz_1Ml2zY+{rWZZQ(J&y6GL`=uTE~rIimvk{Ti7fS~x_bJ3zay?!&cMW)0LPA2w54x2s`w(tW#!^wmIeqIdOSkz&|KMa+R8<V)(?6q3+h1rxMw5nx!3GlJg<=t6dht#|uw<EWWK!y?1ss|6-dAY2k(lY98uh=N*Ib(A!sK=$zw1h|s0l*Xx=DbiI(E)5dV`j~>r#9v_*2c2tQFtj0=Eh5L+VT#AfAj$-73E0pRFev-xM%yF*sok+nblL5xk#tR*|B?P}REKN->4Ik*b>HnzY|Wm8MZB}4FNH>`AT*cCk4_JAS$s`kUC8+%(jYHny^9-HO!Ep+U9J&`U^v2%BX3;pWPrlRDS5K%)(Q!i-H<pama<1)7OfUAk&gY-IQt8_Nxp*FuD_+1#;e!z-Ns3%D%B%>h`qWQN{g-3LpDje?z?6K^hp*ctRi0Gf3Z4;wW;o+$_RhDIJ*dk<EC<q&A6v}yphXOYZZX)9382B1b`1mw^80a<<eKIOJofl9aI~Mk;Nd#$b&B_;LZ4L?_I}!o&igHoYH;`(RwvKp&O0D?Iz&QX%_zu9S5}uuoHd*8*dh@&?v)=P;^9OGn_OL&jM>lnS3ikCb=0u99?wfW@y*?pZ~)m4_X+kf-t77nu=?z=9B{fJqe(P0JI&#E&e>Hx+|;hVpZP2H64v3NiSG@&qgW+JhHk5<|e-#d8h%pUcO#BF3?mr+Bqo6iiWGqFRme)-NR<dk7|{E)CLzSPwxcx^j82X&*NF*T=lUB!<96fR@gae4EG?QE3^cF+j?j@`lQ$8j(t_q&~ps$J17WdR8X>(iRjiU&H3B!QI_WN(|-ijVb<`z#XgWA5yppbISrv-5{>L;YL^x}jt<sA-49BmHLdi?5I&E*BK0Yb%_$iZZqIOsXjwSd)?fPQGl%}8o-?bOI&<fajB~8l$3Im&M_`F1Q|Umhulxq3i$qVa$=Jcc-l3(r@S*wZ2K$oxa;@8zf=I~_fhssKuiFJiiI_gDbx3l$g^vz|YnEi#C>l1`-=Ws&=4nNpQL=2aZlkH5NKCJ2lEMWH^_q4y(1Rri%KXNzEsaVDaVtPv(SSFaXr?qBcM=&ZL<UhNSyJ77g_2Us+aRfX&5CZL^@O21rqpAZeOG@eWb}kM5-yJ%LuVb_xY{g4Z+UMM`HR>B-M;x}?r#zhki_V?AroNc;ZJt_c3oOAyh!=YKH#m}Bz^BT`g{Mt9;)stMwd-y$;zf1SSP+`N==Sz*tmZP^C<nmFcqVQ4aLTdz!gWkqTmaerI9oNV5HUK!(=*A7($^+)@iwU*tT8{;VB%I)dkRzU_g0ayl7aWM1FaHD8j;yKY#rE<&u0zAt3&T_ow)Ow%Y)^4y)p_X<%?t@jvL9`yl#g{-hn6>V^pKLP?$e>034bZhINsH*z!MZH0=TN4PRHOzl_zGpp--thkk$+yDc}a?;!|^m&f1bXMrbcNPT)x>kBEBHhFFa=qYKdKo7KHaB$5N)x5v8Ic{d7655oToFAN9rt>W2M8XN4KmcD9zKn3R-oAE_UYCrPE)>$LjT(hI|x`(`xyozzzXOhfpm4XiZC^#zh0d90!Je+OqB{TVT!};Wpp+nR$0l2vN&{%udpDp4A+_+rnpG~789DQN#Jy(N+SdQO=jTO=fBea^p{^h(-!;LF+Ig#5a&6pP01*LJvtL_@J|EK5syC}U0w=B6-Ul}L)!IOSrelHJyFg6u#09`7X7Vnp9t!QnWgSbh6Z3<ec{NXz|Zj=G<peRyz(Z6m!SAqz^s9?rjMT0U~`_pVvLhXbn9RT*?4D#wBK<(Y?(CYk|{EFl=6)wbb;N~*ds%HiA59>6!kX|OCu*V*sAP+#>X}RYf|ns?zk`cLRXJGvX86l=xb6gBvWp88#oGy$(qFD{m`=BQv#ZJ$%EcpPArf$v=OHh$NmJQ%WsN!3Fcg|T#2a-({(~t+(gmFkYHidZb?3%YEk?=sP*fFCe1M>zh&%<7{&s(poJdkGjpgrpoJjC;)fLnZ;w2x{LLd0Y>SdG-?e=Vp0r-Cd9H=_Um=?I2KBz<y)zeq7$s=1ssmLs1xI-cJuKwzm)UWK;2L8u>LVs?mcgJi8x>g)e{oVch1;msH+do?74;0V6|&+rlZ{>W8k8O6Uy98e>h<?(dry|SN>cZpE-?R;c*sc<e&a}45!#l`#vpBO{W7FY9$sRM;8Mfy-U7bE1lvE@M&D#<jNWtR!^0lX7pVvQ+&kPeU+f+7vx==-B{K}1q^9H4dw&OrIs43wkJnRZzI<CsXipr1ai9p20rH8y4X~ur64UXjzFkONTRD6M&AaLpPPj<(i25KKh53!XIUQr5@LGifE`sEnv&ukK(NBcAMkFA7_UNEeP99_W>8O`tp7Y_Gk-`L?3v|TUCJYgU<xP8+$bV>hm{D`kXeC;L_7S3qpfRD;tHWn#R(hb6tjZI6pDsW9mp>m}4A{RhU!hWgZHsc;Y5eJ^qTZL!znq^8PW&%}<Ex|d4<84(pheTH=4xeSnI~vKd=}2Rb>*=*FfP^4oAT#ex?|=mQc%1+g)Tdlmp~1XPjl@7b)!v#M2?@7GnMeD`h_*|jaRFLZ{2!1V!Kf0q5uWyt&o`J-m5B0T^fTNnGvG2&H{EP=?(D8IS8-9IE+%F)r1&Kep}}S#_Hk535OKC)2R*$Npd2t+CWbDzHLcAfQ7ccl*jBS>Z=oN`qY8uG)wwSZS3rQjM(USsysD$;U9fG`*1Eq=WP?EVR`uEJeLv*WDro18uUrM5bwR4G@JN0S+J6ad9<hqoEg*K0&B`a7$E&|qtl_S1WhU+6ab2`&@+HJC;Zc1GHr(w@xyoC91>+TrE<j>=~K(PI3%>1A`zw;UoP49zPCgBP~p%!22Ew~1!a={_RHCapRXQ<RBvQ>=Gg7%WuVNMtz@1$E69|LzucxGNFjt}5E>1inHZ2y(~qViwROdW*4P@FyBKPG48X=&Y#Tf{y#?y#^Is<*$&^Wm$6Z;r(dmi6N`mV<i_SPw>?w+f6c0b6AAE(!8srJ-6o>$9#XCWgXc5ZeV3rS3Brbg4$)m+og3#S2v@GG92Yelos0jmY?qvzV`6crZlw2Ot-B^RI!D^MC>s7=c`=YDnM|5C!%E7Tf;*k-egopt{w|vBju=T;>1hV*(eRQj>fWFvO?}ShzuV_b}LS}mzOcYS`O7CK=IDI#3boSBn)7yW0GU#Yqc!JkqiM@UN+uhS^T00iGSjc-pgKJy8Jw9xL@J{JJ+l=3lXfSBB*3kZ&=7x6nOH8)$ys(Ibgw~D^PTmZTHuqjTsZCK|@7mS@fo$uOOfMD8H}AF0HUp;7x$dS0Xa|v-06xeQ=~5F-J`B|!v7xe2DT7KPTg72PjvXSiyv@!P(5lOwx-RMas92Zp2obGEqdY76&oa36o4@G+ZKO^rjk9F{hA;dtFiit#K!+t8Cq|d+l1mPe6j8B2aWti@g5kQ-RFjenAGA&TMZ6>pV6a@1A}xy1s3=&}m@@!K{o31iUDu#m=!_@0#a|d`h3O-2A}NIJz1GT`5~u{zC%s*J@sfeKwF(l8vOGU;EG~Apw9yjQaR1yu5{y(qqmY&wy}@UVt$|%Y<VFU?8104<1)y;^*%KzqMF3E+)(pHu=QBA19Hq2>Tg5dci)>G{R2Rr!fDM3&8KMCTnpN-p{?XApTYU9}#zkCEoHA=P1G<9s308$a2fKrJ1N<p<e?A@E2!rhE&O2hEZ}IQD1KB50!_XGl41cF80+YKTitFtQHo?cG$hYGlqd?Bu%#9v}yxTJ&BYP5P!;?PDpmj_=0p{CYt+zA<8~P~b5sx~fs_tA1E+UV232t&I^>WNQk*vHpN9Q{zj@K?OP!Uo26UnH<D(N5qS^wIM;gILXemHr1+BrF8bq8Hb4AD4S_QPQCe(#76UM+FYw6`xpKz}&hJ3c))F28g;>dU*q+xI6b7X_WXl&B+px$19!S!2+MM><ZPF7iH3H$^S>YX=6%uZE=>O;mXA--vCf#*+iB%5LN#G6zaVf?L<YB+7hc3S%8uGZYo?&vnVMTRDUX8r?bhE!&g^hYqmQ-$Pas8FJhDJsM|$B|@RWG86G3VYJYK|1l#0s#l0954F9*XE*UAOIO+gOnecoPeBAw3He$Vd0Ur!V065klM^ut^Z;7gVe3;{ENEnaoaC^L;)zN&npQO9+#}u#RFa8Ah$*L@vRz^DXH}hM0{A_*B<(Z8cb|Lb(UbC#6Frm+I1H#H5Aro06?UkI8ENnvE^fne<3g3FXKV<~j`cFhhrf-yiqd_9kp|eHtLZB1!ok^=7V^t2wlPQaF>SMPY@>gY3~MA`txHcej%oIx3({D`e+&y$ePmPDG)G&T49JCUDt;WCUI7FAf840tYB3TfmO(a)6JMwj`m4;em{5i_*F{~*tg4**W!>FM-J0*o{Ib~rg`z^UH(DB1lih0&HZcG}!@4H|=v2@*w1@!@zqzcp(`iUSwJbUn(JH-xh*smK=7JY=9O`t8c7y0D7~X|XTwd^O-KPSpo<ah!*B}@(<O2E$Yi6*R^X2r->ATbS;y}X-tEWU2ce1+P9SWtY1{P)LIxC_jv{707Vv7?sy&TiQ1xXlT@C|C#;?SBrVFQ98nYk{x1&|k;74Qt3TMbzf(CaZuV$Irr|JVO&Z%`CyoZ5L014jMqh6WX<_qral%4`%}P^Ii`<lq`ZApwN{{)fIkq2erwQJYA%uPH|y{C4fq#;zj~O~HjJ9kQ2df*7l!kqyL)rx&_Rz|3@scAe^&8pM*OI5%NIoT#vWczfDC>7LMp@M!v)9wq2baP)>&Xtl_NO9ZU(dW{+cq=o52*f1x?D#D2cQXZ<Zqw+*XO-<0$M%;X4C1Xc(w}=%ZCSxlrkuiwW5J%SFQmaNs3*vF~lS;UDpSrpTIZVOsW7Lq<DB)2qMhaj(R8XIu=XH_hPqzn9#^%oK(88b$=u$%Ja_Rp=tjvZsXER|Dxuif*U8B~sx?xz{p;dVBuNfRyrsKiS^1&!mPO^PZJ$azA?~g9eE-7UV2O@j)mcx%I68ZS(;^_G7N<)=6h^`f^9cZT>-CCbcOOT&V5tIf6KE}y!dV6I$1C?9=b!bd0p!Jw~^`QzXpJO^vO!}$y4%)mtRb85z<#d=_kZ~cioDrMg846dqm>&#=-ZnpBeSUPDhYIJar=chM*o2+X!>I1F^M4dbrF2J(RceXQ$_XS?4SbC?N_eMn0?Ys~Oy4Pqfr>-F0ZhZ|ozTPhbQN9x=~TVcA_PSII1iP-?ix5l&c#PHF+*3O`+qrvoC3l58}30djJ=jBz}d4fnb(LTz=vAzN5HV~Rf*A2S@Q+vLlrS@s;&<1b+xWK+QFx0lOUlW&rV0ToB>`NE6QW?xc}|rc7emWQ=^Fy9*MbGfd}!julkX|6g<lFXi0V?2AIv$JW4E5MbKbPt$@!&Of0o4q3p+SiXr9#K9J>fCPtr8XqEZ^kCLB+<$Io#WoWCT<#As9N-xV~A{c-uN{fw^dQ>5QrgcTRh@PCm<`rhJ;a&8AObw$aOd!JLB4YBR00kEe8>bC}{P7J3g6YGjxpqj&2$DPJ8%L1wOp%PkH(M>$dUifDyPlEV&P<o*>iP@EL2w)zpQXhC&=DJo<2ZaVv0jX=7ytZVf$nF~*C?4(z6l2c?ost=^9sc2uV*-#C<Io62P^JHBM<n%2*Tt9_lP8V$I~Hbp9)dNT)+;;Ur`erCj!X47CS)ntK7IDf>awf>?))pO`9~O-&x<PF)QJTv|UQgLYY0-Us&0tVUL|&qeq99x*qxH4p4w$S_Uw>ME(`)RA2^XXRotiv!)5`yZsXG8|2)a*hOFwv8K-JRHYMn9W}aY-m|GUx~nycrzA8GQ(KNhk&v3^uSxYN4HFNo96yZ?z0M1o=5wHgx%GKq*#=}PoZvUT@MXH@!c3<4BtPrbU%~po;)*ki^w7MPMS3TGkjKnnaC@2y_2BgV?(twFQr;l;<wWe6IQbAIq?k^udl1D}GE~ni(n)X!Mq{~Z+T{LIZN5D{*nhvTOlQgl*+=d<<P493YjU<nJOV_&hV<9NFm8+vWH!_%cEsiBpr1cY4CYKpx#$Z(Rc<2YAN*c7Z$XC^+8~N6$-Wu5k8!H^d}{Hq)Fr+qLe#a()WT4EXp??{VYz%%{7{|~uWP%uO!4|%k?0RKfU1+MS$s{Z=iAJVN>$G2>m*tf!Ir*iXXLhZqW3k?&d8bVqhj?v&6mgQwza<dH4%AIjfPP_`<{l&lX?#$W8)4NnrWC}!VGZ;&+O8k#y7lL&-ff3_idwytoGUHqkfX_!EHU-AL1TglQWL{Haep6Y;7gtDw0Iahx*QP;g<`Mjx9R?)2ECB_#@SKdqo}StUTb%J%duThf4JxHm#NVnK)cKFz_-B0)VSFUjlX?1drm#WWSIm^hppe?o@V7bxz@Co`OOtwSl&EKO6o?D#nkaihf}?;15^|l!vJ?N;~*60X^g{|8ewS;lD1&<j<75M|tqRMR&TIWyI{_H$;!2Pm$YaR`I)UWP&n!gtQNiJ()ISOUBf~HKAOhuo9pg<Pm!>6w5?EO;@DZQQJ}!0%nxjF-X)L0;alES)L7j5*atC$?6;qpSA-~KN4iXzC3tmgGPqp^?(1HrBw2A^Osbq`a*CjDdI}-Y+h>cs~<!%7fR%UMwIMn({eL%)NSlaX|l1d@W1}sCapmBh0s~{vDHMTdcn<ow)8xG=%9Ohw6||JcC)k&sUz@1#}Ur`=2k$l>+Bx%-s?Xb8&Su-$<ijsJ2Vn00L_`He$%_KVL~*4_{f~FUH^)Ye@{Us12c*#Gc&g8P_sfN{)l<6=!K9~KaSi-XJ&hKa~P&LYwWbSvTl$8R`)L9?>^^8*hlzpTGdnxbh0=YQy4%QOaYH!WkY}#u3LA1bBG2<7r>ZeOrmuo4jQ<uuZy6KrZx<4Y&yx9rgkOYo~apfBD|-c0Tchde5vG`o<q@6&#1S#&w<E+M{iLZ7YD%iz*u_>M3Jt<nM6EE&QTc}6pBg$Aa5Q=j*-hj`rss>eYF0J?x<Eb_lvsoj^>Mi?0IjE-e_sCG@+##{Y@gPCX|jAY!1!J<ohU<Xb)GK-pu~d2{~0<a<iOzTq^#5O;meo7Wcik+h~eI{j{ozzWyXiqCS*OZKb46Nl6Efkx%IuYN8;&ExgLcra@b{)ZE9Z?O1n3@TCkyZW|OJ>s9MfkJmFT`Wl^5qRRX5kld`HI2x%PW?SWQ8;Q@c(WWV$0~JP+?!a{)>d-}I0F_JHZYoms0*lwCADCY<jz^lyS807BjK(;-Ug<tN@p6nAC)sLKELX^;K-pR)1ehbJXwtQ~s2NAraA*|$<>P5|$bw>HkkWhZWAVh5$lSO496F3KYz@;++JGDm-iVe&Gd`ioSA~FW7gK0ECIlkyE})gJJVS-lYcwS6%Xu(~li8uQ!f>3QEKKneV5mI&0_y`q!7x4Q-~Y>h$LKRqa?t|CLe<E+rXGuPBOE8SdAV&~YUIfGpSIMR2mtEq1VD~vA`Fi*GdMK=HUTr=S2P)98U&j>U7UZZ^8du^%D*OnaK28^58T~1_d{i(A?#<oNW)=#h+E`ToKO44l;xC;Np~m{zXN4~=~0nNH?ch63!$2-614;UYS5OpGAMb?NR>-%6CRY>5?IuI^6>f|`%Rs2MPkeH1*Rj?Y>Q1YRp(c=C<7U)ffQ9j-Vhm~F+CVt1JkPzO`YkLSE)Q~ZbIGhB{mra|1-CKZTq1<%#!2aIJU4H6-UtL-nBL-zVUB3eNrwNRkvhRyStkfsJhN)iyBqC>W2uXmV?25RO^uEcjF|d%jbZ33Fmp+swRD~A6Fu(xhBYGObHZFmvGE2owlWK;$V<{GcwHkiMC**`R*cZ4H1TTpJE$Yf^bd;n~=BP;7ykpL<;=}Wi?FmLfpU?;LVJ8TM%PhJ|P_EB1O!WahKQFY#I56o0h(3=+nymG?<~AjCx%$x1VFSN#B2U?BAnc3lN_2BYMjyNStTEDr1i-us}-};F<}NSW@HFRK~4N6+S4kbIaXfdUOC>1%*?w%|hQt^>35ua58;lheiJP4Noy;ag=iqPc&%*iRQ30RpUN?mubVbJ?f40b<dM8hxi;~0%PwU`u=U?CF>;q8y@X=un3+M{SP_q%^Cy-IuSYQ+Sa3T&(>}bqrF;@Hd*YZJWi$Jrp+>~Q+qS=N~>p^(Zkl(HsUcZs4}nk`t!+$9O92skjmJ>nV2|np$NV6(`0d{h2C!?l0Sn3A<>v5f|vd3Z0Y+r5TU|2SKzA4T6j~KlSAoO$UToiaSMM2d#XTs9&=J*7h1^0zc*V7G5;LxV3n+hy5@t<BG{4HI@upsxRmKaR}+i11S$C#OfE&<2z|1DU&H*jLy<Mo#{C*!F$+)*Pw=*9c(J2jOxUpBh@8f(i1HWBHXwJ&xSG@aa--R@pnYm;5C|^4(VP(sUKY6|!?IjP47j4jDsyMA$v%lIf!(@sLnv0}O|!{D_KiH0Q?r`3TR8XS`e(ygg@=q`5yH|FT;UlOPHEKe0KlkW94NzP8!);Oj?H?yNg2^hcb4R<ED9#PamXjvValXsj~%t2VL>=<gOg%+qbpUvfAO&9+gFhjT+ALh4YC^x-VAS^uq5k_*~aT0zmJ8V(tYRF=M`OXj^>}~*+mmi_)plxpuI-i{mHk8e9ABYyc$J*5Ek(@@6c@Va2gpLaW^8)3+GtRYc{yVGi1X`&+XARRlRoYWi`qmTIIFLlVLAn1~Kgu<)yQ;C`_|SbvT>vq0xc|hGL6<MB6~$6RzS~UmH;`?^WQe;0T3-9jiBqG!ztWK4yyc2KWT0o`q5aMd46<)xs7nr0K@dXVC3?B*Rx4VZp;DT7JF`($?-M>ht|XJKgevq9z(MT&T;?xA`#5GHgD#U}m2X=@BR?fXtTAx9ujkly4$Z)RdL#EYBRRPmO5Zm;GP?Z}x_d!T!npku2C(4b+{(72hykrAoj7%^+68HZjSzB@XXuT^9or5ii^=JjSk0Gc+hD)nmW%7H!g6)FIxsehG5<b_0=CF2~dxP{Gq-kcYtp4`-TPYIEuqQ`mt<nbUP#!7RX&9M->36aP{k$R!<5PkYJnE+Sd?MCNWSt-H2L{Yz`!mvPUO(tFeGe%21==?=sJ9Zu&=x<96atftBY)kufR8DklOiOa2!piBNFq|CGMD-W4>8Xf24?XEnnz(?2H#^6d&nF1x)aM{%ja8!X-nLoiPGbj>e;@RgU=vVUKaT?8FHggO;w(ro8fMJ3SXH%|Jj04v{=i291li|S{DnZI>ki?g~{NkDxl`DrbtSHKe5qfQQiFTWqswy>62d-4&SM~CyF0U$8UQ6u5qHy)|ClxqGyXBilYs+XjtTUu(t2ExO+6`^Z7|^x;k*TH`$@+(N7-c=6${d6XZZ9<v%ZBsxl7}e;#@Ft~E~QscR1yb2mf6}ov8pEl3ov;lG(`6tnnz1z&P_fsjK@#;jgMw80RuH@MNjqH&m4+}pF|y-bGzMm7!;{p0oB@|c0k2WXZ-G9PgSIlO=^bH=F3BjQMmVJ@2%}NU4X_3W8?syco&*^?w$uJ?)F1t-q8nK4j*_~`G6OpY%_J7Mofwq3YvH(fc0wx=t8(fTD!?Y!vrNb7U<w+?%-8_I3z@3ZM;E?0O6YvrW*!MV*8J4WaSNGBsb~M^cy{)E~Rc>2HCeLGZK~RiTq;|W0=(+36au|(i?lE($|A*Xb6!3Bi1AhzVOBV6Yf>pdS6daJa%7?7>QJq<>lIa%-2$0Fw=Os>t-ZS2J-K}P3NiU$$bKqP#zM_Pby=y=>l%v5u{|YiIwcEf+SjSLhCf){TNEc!T7r%MV}6gQAN(F%X>772$VJcIF0DK$7s1K?l|`dD(X@2jczFgeV@;rrZ+)`iR_@o9Bu!=LZ<-b+F0OK%OU0h;fx?Vv`;S_Z#l40Xf?3%zpcTFCt&;5E&LDo-<(2`VJvUxjmV^z$9TJym1ZmaMB7Rc9bqP#mDo_(ajc*ER<9O>jT4u&RUUzHgdxuO7leJ9p$~0WUgm4Z$yCeJoA7-Da?cyo<+pl_H)mPFBvN?GMieic1f?$>LD#ND1a!s})yv>sTH@q%$*BX(zfRiC)tAA?k7t)0qbOm)5B1?^{y<qywDcuB4%yTzJm3TkVHzI+8}qLnm`UcS(oY&DOy1Rir-b)>>Cs4y2!#aM);10{tNOf~pdWs0HSR>=UW2^+mnwRmM+&4XcOaU-8cF*zEqH(&2E+-P7Rwc`1nNCnk&`UAN#wmuoX90E;0K<{55x89PEw^XjB-4Jxk_<|HJ$Q$0aXZTh`f6MvHZ-R^!i8@DXg6=PH55b?sXX9_9c`11ugU`U_CBG7b!RL3Oz+Z_zh@@z!58$MFor?N^;B`S<FEzw}^#WLQ6nKB~(|D+MF3@TjZobi(If4y4j1&%iLUdXzl0ag}b<&72S<I*2^i8Ih#JNk;4irX(?(@Px4JQsmc_oEfH12yb&b;0TQs2h6P!c(N<>t+6BZ4)I6a6Q6r$;i2PPgw^P0booP?pkSr`YMh_*uYN*`pwRBC8FlF56kZ@)sv9i?74muxbTl(VPrqTd&jiTR8k)u+MV-LLPA}Gv^<Mo8%eC!mcU?Ep1Mh1;^1-70uh7qlU##Ca^<S@2g3-phMn01AJZt8=%p9ZLsdnrU(I0x9$$h@hGH|JW0-Y8O02u9OtNM0hMX`qe6hAbaR5hrUix~EjCg-`D2%izd=|M8cB1Q{oSXKlIyq1mAaRm+<KeG%M)mZehOUAJijs<}qZldcaKN5xHq>e6~#UMGVO=mx0j;PMKG-O5GTF{Ya8tD9+_1WVUMcOR!)-dhxC`FQkx@bR+D3DTT}rP@7l8Q{*2t>H%O@3Wn<W7kl~DU=Tz?jI!Dmxs<c7k8Cli61&z_9Lan5?8<-kBNR;8S31?X(&naGIyBSVsU)SrMup~QNDUB#Uc%ZBF&sn!R`4+@q5>Ov`W)O7NY3w2Ixz=BEb8EGC{U7z9SLQce<zsxsSprn-q{h0f<i3OZ&yRVk<UZdhqyV2O@hGlZ;P^DE;-y?{*w>e}HeI2NKnTF_|ZnSH!HxBcbAp8};1kWJ}8cGu0`kE^iwV<kA=aqOn@P(1>mvL5U<v)oFUurCh=);>Kv(rTK28j=RCgz%%oGhmY8I>CpQgkn7xMl7lxlKHmd;u)!Re1}aPoL%*t8-7+dLFV(hNy%hJX^FM|_F}%TE81-zWFxbmDp@3M5Im7?iFh%N(A<7JXhhIx3#ZL&Ud;l<2rnQmH=$G>{x3WLQ$qvFWXocA0BTa8+k)3+u8ecnnYBLRk`i^Fvg3LvFQ$Dbn{1j|TO!nR>OkQ+5I~NBX+r0j)sm;}X=dt1O(IEkJ|0w{)AU5Nx*RF_{?Jyg0@f4ujZ&mw_3)A-Gg=xEg=)yD*0!c7QztioBd)RdIL0@uY_OQtJ_K3qLIwLN>NcoB*ST*r-y_ChpY>6kvvs=9xXda8YAeNq6w|;f2@G>b^l)UX!IR50Fr>TC&X}eYT)2X{urCaI-OgwueE>=~p)^^RGiuZosUL%qmiLJKo`!iOrNoM<hz~?MIgeVW^@i6Ayern$3o2G?N46(qMUb^LNpz%gWA&vX+)#JB>KIRA9dIzXL@Fc?!3VYOe<7YLJ_j@k?`~$alZdPrcx*X?Vl%+FNB(<pW^`gj|WwY*Rk=ed=6Ij~TyN}w^0+w6xb3NC*ZMwMd|C(7V7Q@n93UXwBw)uL^L4r6j!)4=D%TOKXl9GPLN#5V>w3}{EV=bxK9$eueD3FZs=b*z3OaxQJ3(7t?!~*#JK=N0KiCb}tI`69xAk+cyW?(FjHWU6n5bxdU4Qh%t-EQDX^tZAr;Wk@Rm{q7|0m6`%E~YEm?^yTHC;dA4W}2xo5i-W?(G%=2>C|}!8~Bb@{=9vFXGCI{$;SoNVKhQWS>5o-R@X$z7%hMg%Donur9$2)byci#Vqu^V=xMO@aVp?1(!_?yA<bO)bnL;CgB?eZ?=iLD;P~q7^Er7pYOh)~p@ED?bl*K}KUip%M%HnVfsPP@M3NC<M(7y~t10ZPekz0y!qA3;wz>OQSk$At!7$wNI|(Ay_uAO(Ut!_n=9~((6nZc^ha);>gK<)HXX1u23Z+aRA+`yV4jqvi8+T(F8vcKDeX;zf4WCM6o{Sj7Euv+LJ48+7AQ9B48#c0Zd3q=lP*b`KYqc);jC%}SM;a?q{;5oY>bOhk*F?F7Y_}#cy2!_C4pDn#VmFG^He&PB;OfiS@ul0`A(@#*>y1b&LsP*IajrnR)pA4o6Nw;-t{86MgS;Ki9*at?QXc7XWmEeiOUJ=DM&TcaMy?w*d*Wp?J8f8ia?uG6rQ+ku=qqhM1{DtDa>6nc-#ou)H3jvRUqwU$p1<dWrIijCM|Z>)QyCLx>Cv4S(CMm6HK+nlqdE*(OXOsq9v%Cij?T|cKYu)F5IjS1QetBmm-<xZsikooUF_8F<rdjxYUNQB%PMWx46bQ7a`}CoGJB#G7@VJ!T_zWGrQ1%mu-0F8X}gs<tDbStJxEWSn##;5ls1jcxY0!T*!AvJN89>8JFKV9')
_load_module('rightplace',
    'c-pmEZExF1lK!q=(Z|6pNROmVu-H4CZxukXm01IhZCLW;27(~8#FoVkMRG|higq^t{hq4sCYuyxCs?e%SZsDz*XvW&)$}~?F?!yXB8%l(^+nDPU($HLQ(_<vDvrfkW^x^sM^WtaEZ!I5k0Ml?2tz_9p^)n``a-Y2$at@Yz24-D%8%tXN}k15<w_jV{Bt2TdAbwjR)JixmZ1{4D)w<%2p>P@9_{2U`hp*JGKn^69Acoy1M95t7J(>IflYI@PLp*Mt3n*2a?3>T_hq&RF=FV`jhOy6olQQ9U&arjl&b<v&9=Ex;!C6sg-AENhJ`CimGuTM{9$Fy^Ey{ygl&{uZ-x4zl2WW=S%73Bq#>v>nafhe$ID(%;BS|PDi-n?`-fr#CGJED4e5o7x!FaDujxE~oGtGseM9xr<o0%XHGT+sy=iJUIBe5GiTC5_MC9o~M1?4}X<ibY%2J0d)B|OR$4~b#7fcLo6+AypdL(=ycgmVK&m-_rfN$j(dz(U4Qh3iY^H^3WE!{tFYu!n_?}43|mf^MhtORMNl=-tNhhnysa4ZSlz+|p6a0wM))kRU}u#^ffs{M?zvJ})pt1YODRKuHD&G18|7-9c>%?G^=n3CPXydSkl51Mvy{`_|%@dg?nKg%d7O6{|x^F*v<0ZCTE2Q%VMLFc*QE9i?1Hq~l@4~Ei8WJ9ImV<*4*D<`)4*p1#)YJFD8K1$#~q}3!XwPIIVDieYYYL*g+t}L~dHRTFEXK1Wtx!w-;nb;Rb$Dq;HjwMu!n!uyQ{iIsn6F>Y{sQe44GZZu#479RHFIHhcw-_BbCLM{k`F!;iKtzGk6x^tAN8*==Av|o2q56a;Qfwj>hl3a%9*YEmCi~qAGqzEviXMVM?DhzDgBb`0a^{MBlxVx<DbS8Fl-wTRmc}tSFX(NqHYr$=agp|D18YNR9Lx%g2kfb_<vCCH@C>+-SREa2TBrLsL@cdjER(g;c;Xuh0eLlSNkc1opdVm0AY1bCGT$o=7xGzE{?k3bH*NrX3nY7!HU!ErbQDvj3<ad;VkmC#^8!}f?BfeZd90pZB|lM02@<6fdK`0oj)BCgJIzB_h#_$BPTYOErhf!=gLl1$n=5`YkOyF9g}RaXzf1&)g@NfpeO+Vbh4AZW3E^cxHp*T#+Qqq&;Zba5C{#j77!1X9zuUq8TtM#&EodcYPyKxl<1-~ItC38ThML%{TL~v6@&LVkbAGHgC9>EUd{A<MipZm|E9_Y4?RmO9R_V=P7GNn#L-uuy9t8;@;^?#DG@zpaF#-+;hMtLl!fIP)*|6t%UXSB;x!ml_eXf>E5$y=l1xJ`HqckacJu?Op*^!_=$?Q-D?Ni1mL>Bfmt)b1UX3FH($=z&ubvvF;CsRm!HM{xsW_B}~!coh87At=(5KCfBtTiT!2-#2k$4GeO6<*N$IGK&HYVJKMLY*|qy}t0S9;Wo~qpdIS`@{HZ`Eh)A^WpyXnx1ddHOt~HdOdPYvD6y$!_6f)A70B+e#ntMp;9EevJYnn19Ca{<t2w(uAr$zgqt~553k3wi9m9}yjiq^_sL!6GmRh+e-PD_zqF<h{lIcV{<0)9Q`vMW!e|W+I7TiBA6=&U1V~A_Ox2~>#3^#|NW2}sIm0Uqe4i*T5!#uoF0(A`lq%opVv8Llj!9{VgY_1HJ0xErk_T*Pwbv-}9K{XSX?FBAI<aZfn2by2yR0${8CQ=VE*oj*Fvs`;+vp#|O%%t8^u4EK2d`D37nrm{GgwQDVVN%3JI$t)H|ec6yPu73m$tGPU){`p^G;@`%AKrp|LH89o1BT$r}xvRN4VN#IsWBwGPyooV-oNP5i>;mM>}9~3MV5x*4PhfaPFI_M*^?x(8K-x?c};5TNOI?{q^L-4P@arL|T4j(v)d+@i8>H0dv9Q!|l_wJ-03`oVi!y+0|d49+pp2v#qnh$a1n~I(r=7UB57&71vtxFn*jYpYFQ$(TurL^^Np_A;MIC5;ox3WdQ;Ld4>{Au?3C-zW0EqJSAwAl({VCqt;V6$FP_0hT60!bVuz|%6xtTBNWN>|D65%FO^Sb)y>V-ayEYaWdiFh+(5z3tsNJf%1=hm1q4rhq={Cgoa}sz56^Hc-ibFaGA-)GHRCvZyg;+hc;x7n=5pz?I{IgH3iy!45=K#9M<0+@RZvMX+$ovZutx1=?8Jvhn8<*C(=v{Z8)K8Z>z2|%M$;gT)eq-X%rhRBc0r|LjGt=hRoymMfjKC)i;|;JtpS=;Yt&Uiw<5Jnjv@)f4;a9aj@+Y<ifVM;G^m$H9u+Iz>1wcIR=3zVSv0pM#U#U$2KkP0tN*tSX1Ia#3Ji-2dTkuYUC$1n7dOb6`MkNEKmPRa-kq%1UR3$l!ceoKwx@g)_*E03Of#zA4s>!xZE9;yK1FB%;v$j#=^rXj3qMvkAO}tYjf<1&s7{)wY?;lC_d6zj8`^YtnvXbd>XXY!;vgOzlxD&k)CAo#@ekX!=GQC$*grho>ZGRk8)#}Bb0`0IHJR#wB1s0qZ!W3n8#VF2pJ}pNkR4D=y&vCleW+7v75hl(jR(r_)pN5rs3P_}$ct8bCZ{*~7(Z>gtqC=fD$TG7lYYC25YJ8IvTlc;+8b^4ic|3twNc@7-4{niIY*ti&@MrV4@y{kr}xnGpE3W$d-}o-X+fDWXVloZ9<YXVtpe(X=}<=T(LaREg8O{oI#sb+Q_+t2DP_zBEY+<(iG;+yp=M!F)up5kh)o{wv#X$ni-Z+yYMctF!bJH<XXIdr#G*<Ko>-^3#;!}M8h(KB2QH4QgO@F@Z2?|!oY+oJ$VY@>vQMJF@0E`-=dEV@vpN>+&uo*s@kbylq?<bjCO#7JIf)ACaN&4>BP|i?i!e{KMB2P?qN#2*FsJ(+=z%IyXT0Af#W0LE8=x2DV%mY-c8;kFJy-wyqe!~lfto4%>_n}75}Hpv;-9r+zu+Y&?Q0;fX|(VO2QD*M9S7t&i7HEKV4I!{w|;15Wf7}y{9lk#qk=jX(nv{1oIDT;+GEaWEci}K()K47AyZcQvT2+uI!~~y1y|kJ<AO}DU4eEaOk;Y>DpKp?(_}gQ>;0onwmuKqgUZ0n={j5C>=#FwAEyVEkKQ;GA183Q@!i#g3Gz^ViW!{ls?#vn>#w@98y~gu;m8SG#rHlD6;p=jwmKv_gmW^NW&yR@TQ&Hv#dq)0uItY2s`v9uD%b7NYI9?*f8XXD0KBQ?KqCX0v)YZDq@#{KwNFq42gARmQR2_p9DOZQUlU%`p+9ek3?DpUVqu}-d#2hN@J+pgcV~(}e(3Z+xDvlKzS_c`CbkU=?7rl(t?->VlEqpjA&|l-!XVZvkJg`y4#eUf#4?sE6`Oty*NB&5g<~tYo#lH~Cu-{MEGqo^5FfG8fNAr+Rl(RUlcOkX0_@kln(BHBYKpn#NH<^yc`SY)t?1-H31Cs%*xauuK48p$_voj0>B<H(v92&$4q3k#`3zlRz~db4eQO<fDl%-~x=C!X+H*(_N*jz0)lkKy^uB2`0+7q0TTGe2sY@AVe@F+mB=qaOuk4jW^NwQZH6(H=pF6j;84Db(Q4Q5Q6?|&%H+<b!XS)S0$t_x+ir()aSv5YOMwRbCwJC{n1|8t>+&R5>R;;c~sloEXesp>rH1<9xOJz(QBu(S77VAwPXo^r9@)i^u$L79N6IYvpftR$`<&#+dhxe!k{-(q1l=!KCYv!p0c-`yLgzmPY1h%L4ey7e(cW4x>OxnN?zc0?#p;JW{zL!4?0i88q1qdf~i>;eqsY@CaMcG+TXb91%f7n5zRY|lME87)C1s~eytNrY3qOA{^kfutewQ5|oQ;qtQ82l@L_6rKwM4QikQL%&^JDDF}u6*y(gbD@vcfR($YFuqqS5(vv)z@Eq=BPg9(ESKM&B)nh9P=$C)v!O1I&%7cpgLT#Q}DA-oFY$!0T<4oN}UdtqOO;lRa~pusGA)LD}%~(vq2qd&S|#3M{3?4=+^&pS2LvPLGC>S*8F8e$>e`7PY`3BCO9?hRpW(GwY!mRd7RnCma@;oI9<=X_~VA5=&ofOr06<l1RS%SC!oig>M~R4UJ6sEwH$<|$*eQAc~4p%-`v&OyJsxXl7iSoyOf`#?rYtxH<LO^U-9QP06`dyuL7{D7T;|xII8>BHj(ity7nipIyI9~3dfN4po<HPeQRs3LTdbWYhpLT=$$#!Vr$xyYDcxp=#v(wZ!))f`_H;6J*P=J3iE`PQK+T(_RX8_LvjTgY|#$LKrxdP&B5<QkIsw1CRmulQ|d3s2K*_6_@Z(uVJpzcNbgRYqzfosiQ8gNmwDM?o*la5f+BO_-W*~@+a8^<dScn%8}prDyJVWxGqv2B;niGN-$3hy&#LsD!NA;0J1^-mXi=%|tett)SbOq&D#guATYlTJdT7Qw@@R|72_|4!htgZCv{$!gTg0otq4nPO1KS*Q0D`-$0ST?O*UqOCMr4!rzttG&MtRu?V|r72j0v}ff3zThK1!4&<3V3U&q<mqbGyQax?VRBRQE#N0srd7P?P9u(BU-UdDgEwKrJWw80ps?r8d9sM&iFgq+|F`Zyf#4-H%GS3oi3ArmmV|X6Q4Es4Qc}BVMI<hA0=i8EEK+gWm*Bc8~Ic+Y|i4x#6m#lw7TDV|$B$?w`k0Rnq->D^EHd65AJ<@EI(ma=fe2d48p7e2#u^?0@N?#J3=5^wf33RNs=ZWagf%AxyQp<HpQsTeyu1$4I9se&Kd6=H#P&!S&U`b}{xznJfCPV`)-TM^-7*>=Mz*-<JIOd<HQ+oHC-Gg#BE#`n(IjWC^3!Ii*bZ>#eFjLDC<Qypl(-*nAIXazi6CRBiA&t26@mF!zaosqOfKob1qQ`UMO3{-9-_*FH2dhoD}^MgQ4GZKEm05aBlTnGf60$4fd%eP^4h?Ydhf0f1@N^mMAaHF^cT{|B~zmuL')

_build_package('c-nPPL23gr47~dlBIl()$SDxW8%i;XBX3N+mXV#5{yyGaE7?-&i_u6L&5ReG-~+;xSt>Xz4lgu-yQ0)Gz{IJNLy0_q&^*)rFkWkp=*akG+i~(?RE{G{+bH$0pnZhW7!v6SJt$RMGNyK7q(p+1tVb7Os6RFf`w(f<>PYEqftBf$@_p8sn>ZAjMdHPNv)s<iH)E{D7_Egpd>UwP_gmd=SkaY6tDeHET(Z#Worof9E?RB8DfF+yKLhGh8{O9X(#Bi^zswU0qLZ=')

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
    ForecastConfig, cascade as C, charts, event_spans, rightplace as RP,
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
        ["Total constrained", "Manifold profiles", "CPS profiles", "Wedges",
         "Reservoir & Well"],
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

    split = st.toggle(
        "Split the well step: real capacity deficit · catch-up from spare capacity · "
        "stranded capacity", value=True, key="out_split",
        help="Shows the well capacity gap as the deficit at wells that really lack "
             "capacity, minus the OE catch-up that wells with spare capacity deliver, "
             "plus capacity the per-event calculation leaves unused. The spare capacity "
             "that no target needs is drawn beside the chain.")
    left, right = st.columns([3, 2])
    with left:
        if split:
            wd = rp_well_days(st.session_state["_data"], _cfg_key(cfg), basis_label,
                              f"{cfg.report_year}-01-01", f"{cfg.report_year}-12-31", True)
            plot(rp_bricks_fig(wd, basis_label,
                               f"Deferment flying bricks vs {basis_label} — {cfg.report_year}"))
        else:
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


# ------------------------------------------------- reservoir & well page

RP_STEP_COLORS = {
    "Well capacity deficit": charts.STAGE["WELL_LOSS"],
    "Catch-up from spare cap.": charts.STAGE["CATCH_UP"],
    "Stranded (event split)": "#b45309",
    "Manifold deferment": charts.STAGE["MAN_LOSS"],
    "CPS deferment": charts.STAGE["CPS_LOSS"],
    "Plant efficiency": charts.STAGE["PLANT_LOSS"],
    "AWP&B injection": charts.STAGE["FINAL"],
    "Constrained rate": charts.STAGE["FINAL"],
}


@st.cache_data(show_spinner="Balancing well capacity against the target…", max_entries=16)
def rp_well_days(data: bytes, key: str, basis_label: str, start: str, end: str,
                 plant: bool = True) -> pd.DataFrame:
    res = run_forecast(data, key)
    p_oe = _cfg_from_key(key).plant_oe if plant else 1.0
    return RP.well_days(res, BASIS[basis_label], start, end, p_oe)


def rp_bricks_fig(wd: pd.DataFrame, basis_label: str, title: str, height: int = 500):
    steps = RP.bricks(wd, basis_label)
    steps[0]["color"] = (charts.STAGE["RMT_NET"] if basis_label == "RMT Net"
                         else charts.STAGE["RMT_OE"])
    for s_ in steps[1:]:
        s_["color"] = RP_STEP_COLORS.get(s_["step"], "#94a3b8")
    t = RP.totals(wd)
    extra = ({"catch_up": t.TOTAL_RMT_OE - t.TOTAL_RMT} if basis_label == "RMT Net"
             else {"split_first": (t.TOTAL_RMT, t.TOTAL_RMT_OE - t.TOTAL_RMT)})
    ghost = None
    if t.SPARE_UNUSED > 1e-6:
        ghost = ("Spare well capacity", float(t.SPARE_UNUSED),
                 float(t.BASIS - t.DEFICIT + t.CATCHUP_USED))
    return charts.flying_bricks(steps, title, ghost=ghost, height=height, **extra)


def _fmt_table(df: pd.DataFrame, gradient: dict[str, str] | None = None):
    num = df.select_dtypes("number").columns
    sty = df.style.format({c: "{:,.1f}" for c in num})
    for col, cmap in (gradient or {}).items():
        if col in df:
            sty = sty.background_gradient(subset=[col], cmap=cmap)
    return sty


def page_reservoir_well(data: bytes, res: dict, cfg: ForecastConfig) -> None:
    st.caption("Profile, flying bricks, capacity surplus / deficit and activity value for "
               "any reservoir, station or set of wells. Manifold and CPS deferment are "
               "shared out to wells pro rata to their agreed target.")
    top = st.columns([1.3, 1.6, 3])
    with top[0]:
        basis_label = basis_radio("rw_basis")
    with top[1]:
        period = st.radio("Period", [f"Reporting year {cfg.report_year}", "Whole forecast"],
                          horizontal=True, key="rw_period")
    if period.startswith("Reporting"):
        start, end = f"{cfg.report_year}-01-01", f"{cfg.report_year}-12-31"
        when = str(cfg.report_year)
    else:
        start, end = cfg.start_date.isoformat(), cfg.end_date.isoformat()
        when = f"{cfg.start_date:%b %Y}–{cfg.end_date:%b %Y}"

    wd_all = rp_well_days(data, _cfg_key(cfg), basis_label, start, end, True)
    if wd_all.empty:
        st.warning("No well data in this period.")
        return

    f = st.columns(3)
    reservoirs = sorted(wd_all["Reservoir"].astype(str).unique())
    pick_r = f[0].multiselect("Reservoir", reservoirs, default=reservoirs, key="rw_res")
    sub = wd_all[wd_all["Reservoir"].astype(str).isin(pick_r)]
    stations = sorted(sub["CPS"].astype(str).unique())
    pick_c = f[1].multiselect("CPS", stations, default=stations, key="rw_cps")
    sub = sub[sub["CPS"].astype(str).isin(pick_c)]
    wells = sorted(sub["WELL_NAME"].astype(str).unique())
    pick_w = f[2].multiselect("Wells (empty = all)", wells, default=[], key="rw_wells")
    if pick_w:
        sub = sub[sub["WELL_NAME"].astype(str).isin(pick_w)]
    if sub.empty:
        st.info("Nothing selected.")
        return

    t = RP.totals(sub)
    scope = (", ".join(pick_w[:3]) + ("…" if len(pick_w) > 3 else "") if pick_w else
             ("All reservoirs" if len(pick_r) == len(reservoirs) else ", ".join(pick_r)))
    k = st.columns(7)
    k[0].metric("Wells", f"{int(t.WELLS):,}")
    k[1].metric(f"{basis_label}", f"{t.BASIS:,.1f}")
    k[2].metric("Well capacity", f"{t.TOTAL_WELL_CAPACITY:,.1f}",
                f"{t.TOTAL_WELL_CAPACITY - t.BASIS:+,.1f} net", delta_color="off")
    k[3].metric("Capacity deficit", f"{t.DEFICIT:,.1f}",
                f"{t.DEFICIT / t.BASIS:.1%} of {basis_label}" if t.BASIS else None,
                delta_color="off")
    k[4].metric("Spare capacity", f"{t.SURPLUS:,.1f}", "above the target", delta_color="off")
    k[5].metric("Stranded (event split)", f"{t.STRANDED:,.1f}", "counted as gap",
                delta_color="off")
    k[6].metric("AWP&B injection", f"{t.AWPB:,.1f}",
                f"{t.AWPB / t.BASIS:.1%} of {basis_label}" if t.BASIS else None,
                delta_color="off")

    tab_prof, tab_rp, tab_act = st.tabs(
        ["📈  Profile & flying bricks", "⚖️  Right place, right volume",
         "🛠️  Activities: where they add capacity"])

    # ---------------------------------------------------------- profile
    with tab_prof:
        day = RP.daily(sub)
        plot(charts.rp_profile(day, "BASIS", basis_label,
                               f"{scope} — profile with wedges vs {basis_label} · {when}"))
        st.caption("Coloured wedges are the agreed target each event class delivers, as the "
                   "cascade credits it. The brown hatched band is capacity the wells have "
                   "but the per-event split does not credit (stranded). The grey hatched "
                   "band is what is still unmet up to the larger of RMT Net and the well's "
                   "usable capacity. The green line is AWP&B injection after the manifold, "
                   "CPS and plant losses shared out to these wells.")
        left, right = st.columns([3, 2])
        with left:
            plot(rp_bricks_fig(sub, basis_label,
                               f"{scope} — flying bricks vs {basis_label} · {when}"))
        with right:
            steps = RP.bricks(sub, basis_label)
            tbl = pd.DataFrame([{"Step": s_["step"], "mbd": s_["value"],
                                 f"% of {basis_label}": s_["value"] / t.BASIS * 100
                                 if t.BASIS else 0} for s_ in steps])
            st.markdown(f"**Chain for the selection — {when} average**")
            st.dataframe(_fmt_table(tbl), width="stretch", hide_index=True)
            st.caption(f"Spare well capacity not needed by any target: "
                       f"**{t.SPARE_UNUSED:,.1f} mbd** (hatched green brick). It sits on "
                       f"wells that already meet their target, so it cannot fill the "
                       f"deficit elsewhere.")

        by = st.radio("Compare the chain by", ["Reservoir", "CPS", "Manifold"],
                      horizontal=True, key="rw_cmp")
        keycol = "FAC_MANIFOLD" if by == "Manifold" else by
        rows = []
        for name, g in sub.groupby(keycol, dropna=False):
            row = {by: name}
            for s_ in RP.bricks(g, basis_label):
                row[s_["step"]] = s_["value"]
            rows.append(row)
        cmp_df = pd.DataFrame(rows).fillna(0.0)
        cmp_df["Delivered %"] = np.where(cmp_df[basis_label] > 0,
                                         cmp_df["AWP&B injection"] / cmp_df[basis_label] * 100,
                                         0.0)
        st.dataframe(_fmt_table(cmp_df.sort_values(basis_label, ascending=False),
                                {"Well capacity deficit": "Oranges_r",
                                 "Delivered %": "RdYlGn"}),
                     width="stretch", hide_index=True)

    # ------------------------------------------------ right place, right volume
    with tab_rp:
        st.markdown(
            f"**Where we have spare well capacity and where we are short of "
            f"{basis_label}.** Spare capacity on one well cannot inject another well's "
            "target, so the field net number hides capacity sitting in the wrong place.")
        k = st.columns(6)
        k[0].metric("Gross deficit", f"{t.DEFICIT:,.1f}", f"{(sub.groupby('WELL_NAME').DEFICIT.sum() > 1e-6).sum()} wells short", delta_color="off")
        k[1].metric("Gross spare", f"{t.SURPLUS:,.1f}", f"{(sub.groupby('WELL_NAME').SURPLUS.sum() > 1e-6).sum()} wells", delta_color="off")
        k[2].metric("Net (capacity − target)", f"{t.TOTAL_WELL_CAPACITY - t.BASIS:+,.1f}")
        k[3].metric("Wrong place", f"{t.REBALANCE:,.1f}",
                    "deficit the spare could cover if it sat on the right wells",
                    delta_color="off")
        k[4].metric("True shortage", f"{t.TRUE_SHORT:,.1f}",
                    "needs new capacity", delta_color="off")
        k[5].metric("Stranded (event split)", f"{t.STRANDED:,.1f}",
                    "well has it, model counts it as gap", delta_color="off")

        group = st.radio("Net surplus against deficit inside each", ["Reservoir", "CPS",
                         "Manifold", "Reservoir × CPS", "Well"], horizontal=True,
                         key="rw_group", index=0)
        keys = {"Reservoir": "Reservoir", "CPS": "CPS", "Manifold": "FAC_MANIFOLD",
                "Reservoir × CPS": ["Reservoir", "CPS"], "Well": "WELL_NAME"}[group]
        roll = RP.rollup(sub, keys)
        if isinstance(keys, list):
            roll["Group"] = roll[keys[0]].astype(str) + " · " + roll[keys[1]].astype(str)
            label_col = "Group"
        else:
            label_col = keys
        plot(charts.balance_bars(roll, label_col,
                                 f"Spare vs deficit by {group.lower()} — {basis_label} · {when}",
                                 basis_label))
        st.caption("Left: deficit at wells whose capacity is below the target. The hatched "
                   "amber part could be covered by spare capacity on other wells in the "
                   "same group; the red part is a true shortage even if the group's spare "
                   "were perfectly placed. Right: spare capacity above the target. "
                   "Diamond: net. Netting is done day by day.")

        plot(charts.cap_scatter(RP.per_well(sub), basis_label,
                                f"Every well: {basis_label} target vs capacity · {when}"))

        show = roll.rename(columns={
            "FAC_MANIFOLD": "Manifold", "WELL_NAME": "Well", "BASIS": basis_label,
            "TOTAL_WELL_CAPACITY": "Well capacity", "DEFICIT": "Deficit",
            "SURPLUS": "Spare", "NET": "Net", "REBALANCE": "Wrong place",
            "TRUE_SHORT": "True shortage", "STRANDED": "Stranded",
            "TOTAL_SUBSURFACE_AGREED": "Agreed"}).drop(columns=["Group"], errors="ignore")
        order = [c for c in ["Reservoir", "CPS", "Manifold", "Well", "Wells", "Wells short",
                             "Wells with spare", basis_label, "Well capacity", "Net",
                             "Deficit", "Wrong place", "True shortage", "Spare", "Stranded",
                             "Agreed"] if c in show]
        show = show[order]
        st.dataframe(_fmt_table(show, {"Deficit": "Oranges", "Spare": "Greens",
                                       "True shortage": "Reds"}),
                     width="stretch", hide_index=True)
        st.download_button("Download surplus / deficit table (CSV)",
                           show.to_csv(index=False).encode("utf-8-sig"),
                           file_name=f"WI_right_place_{group.replace(' ', '')}.csv",
                           mime="text/csv", key="rw_dl_rp")

    # ------------------------------------------------------------ activities
    with tab_act:
        st.markdown(
            "**How much capacity do NWD, RWO, PIC and Rigless jobs add, and does it land "
            f"where a well is short of {basis_label}?** Useful capacity closes a deficit; "
            "excess goes to wells that already had enough.")
        summ = RP.activity_summary(sub)
        if summ.empty:
            st.info("No activity adds capacity to the selected wells in this period.")
            return
        k = st.columns(len(summ) + 1)
        for col, (_, r) in zip(k, summ.iterrows()):
            col.metric(f"{r.Activity} · {int(r.Wells)} wells", f"{r['Capacity added']:,.1f}",
                       f"{r['Useful %']:.0f}% useful", delta_color="off")
        tot_cap, tot_use = summ["Capacity added"].sum(), summ["Useful (closes deficit)"].sum()
        k[-1].metric("All activities", f"{tot_cap:,.1f}",
                     f"{tot_use / tot_cap:.0%} useful" if tot_cap else None, delta_color="off")

        c1, c2 = st.columns([2, 3])
        with c1:
            plot(charts.activity_bars(summ, "Activity",
                                      f"Capacity added by activity · {when}"))
        with c2:
            g_by = st.radio("Where", ["Reservoir", "CPS", "Manifold"], horizontal=True,
                            key="rw_act_by")
            gk = "FAC_MANIFOLD" if g_by == "Manifold" else g_by
            pw = RP.per_well(sub)
            pw["Useful"] = sum(pw[f"{c}.USEFUL"] for c in RP.ACTIVITIES)
            pw["Excess"] = sum(pw[f"{c}.EXCESS"] for c in RP.ACTIVITIES)
            grp = pw.groupby(gk, dropna=False)[["DEFICIT", "Useful", "Excess"]].sum()
            grp["Deficit before"] = grp["DEFICIT"] + grp["Useful"]
            grp["Coverage %"] = np.where(grp["Deficit before"] > 0,
                                         grp["Useful"] / grp["Deficit before"] * 100, 0.0)
            grp = grp.reset_index()
            plot(charts.need_vs_work(grp, gk, f"Need vs work by {g_by.lower()} · {when}",
                                     basis_label))
        st.caption("Capacity is credited in the order BASE → NWD → RWO → PIC → Rigless on "
                   "each well and day. *Credited in model* is what the cascade's "
                   "per-event calculation gives the job; when it is below *Useful*, the "
                   "job's capacity is real but the event split strands it.")

        by_res = RP.activity_summary(sub, "Reservoir")
        if not by_res.empty:
            st.markdown("**By reservoir and activity**")
            st.dataframe(_fmt_table(by_res, {"Useful %": "RdYlGn"}),
                         width="stretch", hide_index=True)

        st.markdown("**Job by job — is each one in the right place?**")
        jobs = RP.activity_wells(sub, res.get("spans"))
        pick = st.multiselect("Activity", list(RP.ACTIVITIES),
                              default=[a for a in ("RWO", "Rigless") if a in set(jobs.Activity)]
                              or list(RP.ACTIVITIES), key="rw_jobs")
        jobs_v = jobs[jobs.Activity.isin(pick)]
        verdict_colour = {"Right place": "background-color:#dcfce7;color:#166534",
                          "Partly needed": "background-color:#fef3c7;color:#92400e",
                          "Little need": "background-color:#fee2e2;color:#991b1b"}
        sty = (_fmt_table(jobs_v, {"Useful %": "RdYlGn"})
               .map(lambda v: verdict_colour.get(v, ""), subset=["Verdict"]))
        if "Event date" in jobs_v:
            sty = sty.format({"Event date": lambda d: "" if pd.isna(d) else f"{d:%d %b %Y}"})
        st.dataframe(sty, width="stretch", hide_index=True, height=420)
        st.caption("Right place ≥ 70 % of the added capacity closes a deficit · Partly "
                   "30–70 % · Little need < 30 %. *Deficit left* is what the well still "
                   "lacks after all its jobs.")

        st.markdown("**Wells still short with no activity in the period — candidates**")
        cand = RP.untreated_deficit(sub, 20).rename(columns={
            "BASIS": basis_label, "TOTAL_WELL_CAPACITY": "Well capacity",
            "DEFICIT": "Deficit"})
        st.dataframe(_fmt_table(cand, {"Deficit": "Oranges"}), width="stretch",
                     hide_index=True)
        st.download_button(
            "Download activity tables (Excel)",
            excel_bytes({"Summary": summ, "By reservoir": by_res, "Jobs": jobs,
                         "Untreated deficit": cand}),
            file_name="WI_activity_value.xlsx", key="rw_dl_act",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")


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
    st.session_state["_data"] = data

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
        elif page == "Reservoir & Well":
            page_reservoir_well(data, res, cfg)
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
