<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './RisottoPot.svelte';
  import { plate } from './PierogiFood.svelte';
  import { timer } from './PadThai.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { lid, bubbles, paste } from './OssobucoFood.svelte';
  import { pour } from './BahiaStyleMoquecaPrawnStewFood.svelte';
  import { ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { vessel, tin, bite, groups, meats, curry, type Ingredient } from './SamlarKariKhmerRedCurryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const off=$derived(step===18?ease(p,.03,.29):0);
  const scale=$derived(step===18?.72:1);
  const hobX=$derived(step===18?95:160);
  const heat=$derived(step<=9?1.18:step===10?1.18-.38*ease(p,0,.2):step<=15?.8:step===16?.8-.38*ease(p,.26,.45):.42);
  const fondSites=sites(18), crystals=sites(18);
  const simmer=$derived(step===16?ease(p,.04,.28)-.65*ease(p,.29,.47):step===17?.48:step===18?.48*(1-off):0);
  const stir=$derived(step===10?part(p,.40,.96):step===11?part(p,.59,.97):step===12?part(p,.15,.98):step===14?part(p,.59,.97):step===15?part(p,.72,.98):step===18?part(p,.64,.98):0);
  const rub=$derived(step===13?part(p,.65,.98):0);
  const onionCook=$derived(step===10?ease(p,.45,.93):Number(step>10));
  const milk=$derived(step===13?ease(p,.095,.34):Number(step>13));
  const broth=$derived(step===13?ease(p,.445,.64):Number(step>13));
  const red=$derived(step===12?.49*ease(p,.18,.45)+.51*ease(p,.49,.95):Number(step>12));
  const coat=$derived(step>=13?.68:red*.85);
  const swivel=$derived(Math.sin(stir*4*Math.PI));
  const clocks:Record<number,[string,number,number]>={7:['2 min',.31,.98],8:['5–7 min',.35,.95],10:['4 min',.43,.95],11:['1 min',.6,.95],12:['1 min',.43,.95],16:['15 min',.59,.98],17:['5 min',.68,.98],18:['1 min',.66,.97]};
  const skims=[[0,1,5,9],[2,6,7,10],[3,4,8,11]];
  type Site=typeof meats[number];
  function lip(side:number){return side*48;}
  function dish(t:number,side:number){
    const angle=-side*38*(ease(t,.045,.20)-ease(t,.77,.94));
    const retreat=ease(t,.78,1);
    return {angle, x:lip(side)+side*60*retreat,y:-52-19*retreat,retreat};
  }
  function rest(s:Site,side:number){return {x:lip(side)+side*42+s.x*.44,y:-52+s.y*.39};}
  function feed(s:Site,n:number,t:number,side:number){
    if(t>=1)return {x:s.x,y:s.y,size:1,angle:s.angle};
    const at=.20+.38*s.i/(n-1), slide=1-ease(t,at-.14,at), fall=part(t,at,at+.18);
    const d=dish(t,side), a=d.angle*Math.PI/180;
    const dx=(side*42+s.x*.44)*slide, dy=s.y*.39*slide;
    const sx=d.x+dx*Math.cos(a)-dy*Math.sin(a), sy=d.y+dx*Math.sin(a)+dy*Math.cos(a);
    return {x:mix(sx,s.x,fall),y:mix(sy,s.y,fall*fall),size:.65+.35*fall,angle:s.angle+d.angle*(1-fall)};
  }
  function movement(kind:Ingredient){
    if(step===8 && kind==='chicken')return part(p,0,.36);
    if(step===10 && kind==='onion')return part(p,.08,.51);
    if(step===11 && kind==='garlic')return part(p,0,.34);
    if(step===11 && kind==='ginger')return part(p,.33,.64);
    if(step===15 && kind==='chicken')return part(p,0,.72);
    if(step===17 && kind==='shoot')return part(p,.19,.49);
    if(step===17 && kind==='pepper')return part(p,.47,.77);
    if(step===18 && kind==='basil')return part(p,.29,.70);
    return 1;
  }
  function loadVisible(kind:Ingredient){
    if(kind==='chicken')return step===8 || step>=15;
    if(kind==='onion')return step>=10;
    if(kind==='garlic')return step>=11;
    if(kind==='ginger')return step>11 || (step===11 && p>=.33);
    if(kind==='shoot')return step>17 || (step===17 && p>=.19);
    if(kind==='pepper')return step>17 || (step===17 && p>=.47);
    return step===18 && p>=.29;
  }
  const kinds=['onion','garlic','ginger','chicken','shoot','pepper','basil'] as const;
  const turnPieces=[1,9,7];
  function flip(i:number){const k=turnPieces.indexOf(i);return step===8 && k>=0?part((p-.38)*3/.55,k,k+1):0;}
  function cook(kind:Ingredient){return kind==='onion'?onionCook:kind==='chicken' && step===8?ease(p,.37,.93):kind==='basil'?ease(p,.66,.97):kind==='pepper' && step===17?ease(p,.72,.98):1;}
</script>

{#snippet plateAt(t:number,side:number)}
  {@const d=dish(t,side)}
  <g transform="translate({d.x} {d.y}) rotate({d.angle}) translate({42*side} 0) scale(.63 .68)" opacity={1-d.retreat}>{@render plate()}</g>
{/snippet}

{#snippet additions()}
  {#each kinds as kind (kind)}
    {#if loadVisible(kind)}
      {@const t=movement(kind)}
      {@const side=step===15 && kind==='chicken'?-1:1}
      {#if t<1}{@render plateAt(t,side)}{/if}
      {#each groups[kind] as s (s.i)}
        {@const a=feed(s,groups[kind].length,t,side)}
        {@const f=kind==='chicken'?flip(s.i):0}
        {@const lift=Math.sin(Math.PI*ease(f,.19,.79))}
        {@const flipFace=1-.91*Math.sin(Math.PI*ease(f,.24,.71))}
        {@const float=t===1?(kind==='onion'||kind==='garlic'||kind==='ginger'?1:kind==='basil'?.8:.45):0}
        {@const ripple=swivel*float}
        {@const heft=kind==='chicken'?.83:1}
        {@const aCoat=(kind==='chicken' && step===15)?coat*ease(t,.48,.89):coat}
        <g transform="translate({a.x-ripple*s.y*.46} {a.y+2*ripple*s.x/62-9*lift}) rotate({a.angle*(kind==='chicken'?.56:1)+ripple*8+23*lift}) scale({a.size*heft} {a.size*heft*flipFace})" opacity={kind==='onion' && step>=13?1-.56*milk:(kind==='garlic'||kind==='ginger')?1-.80*milk:1}>
          {@render bite(kind,s.i,cook(kind),aCoat)}
        </g>
      {/each}
    {/if}
  {/each}
{/snippet}

{#snippet finishTurning()}
  {@const time=3*part(p,.38,.93)}
  {@const k=Math.min(2,Math.floor(time))}
  {@const s=meats[turnPieces[k]]}
  {@const f=time-k}
  {@const reach=ease(f,.01,.19)-ease(f,.79,.98)}
  {@const lift=Math.sin(Math.PI*ease(f,.19,.79))}
  {#if reach>0}<g transform="translate({s.x+14*(1-reach)} {s.y-9*lift-22*(1-reach)}) rotate({17*lift}) scale(.83)" opacity={Math.min(1,reach*4)}>{@render tongs(1-reach)}</g>{/if}
{/snippet}

{#snippet removeChicken()}
  {@const time=part(p,.10,.95)*3}
  {@const enter=ease(p,0,.10)}
  <g transform="translate({-120*(1-enter)} 0)">{@render plateAt(0,-1)}</g>
  {#each skims as batch,b (batch)}
    {@const f=part(time,b,b+1)}
    {@const gather=ease(f,.19,.36)}
    {@const carry=ease(f,.36,.78)}
    {@const set=ease(f,.78,.9)}
    {@const cx=-42+b*41}
    {@const dx=mix(cx,-90,carry)}
    {@const dy=mix(0,-53,carry)-24*Math.sin(carry*Math.PI)}
    {#if f>0 && f<1}
      {@const reach=ease(f,0,.19)-ease(f,.88,1)}
      <g transform="translate({dx+14*(1-reach)} {dy+3-26*(1-reach)}) rotate({10*carry+22*set})" opacity={Math.min(1,reach*6)}>{@render slotted()}</g>
    {/if}
    {#each batch as i,j (i)}
      {@const s=meats[i]}
      {@const target=rest(s,-1)}
      {@const x=mix(mix(s.x,dx+(j%2?7:-7),gather),target.x,set)}
      {@const y=mix(mix(s.y,dy+(j<2?-3:3),gather),target.y,set)}
      <g transform="translate({x} {y}) rotate({s.angle*.56}) scale({.83*(1-.35*carry)})">{@render bite('chicken',i,1,0)}</g>
    {/each}
  {/each}
{/snippet}

{#snippet base()}
  {@render vessel('#806454')}
  {@const amount=step===7?ease(p,.055,.32):1}
  {#if amount>0}
    <g transform="scale({.85*Math.sqrt(amount)} {.67*Math.sqrt(amount)})" opacity=".76">
      <path d="M-76 -1 Q-70 -11 -46 -13 Q-22 -18 -3 -17 Q20 -19 44 -13 Q66 -13 75 -5 Q84 1 66 8 Q45 15 15 16 Q-6 21 -34 15 Q-63 13 -73 7 Q-80 4 -76 -1Z" fill={step<9?'#d9aa56':'#b77f3e'} stroke="#aa7e42" stroke-width="1.3"/>
      <path d="M-65 -1 q11 -8 33 -8 M16 12 q18 0 34 -5" fill="none" stroke="#f7d888" stroke-width="2"/>
    </g>
  {/if}
  {#if step===7 && p>.31}
    {#each [-38,-10,23,48] as x,i (x)}
      {@const wave=Math.sin(p*29+i*2)}
      <path d="M{x-9} {i%2?2:-4} q8 {-2+wave} 19 {-1+wave}" fill="none" stroke="#fff0ab" stroke-width="1.8" opacity={ease(p,.36,.67)*(.65+.25*wave)}/>
    {/each}
  {/if}
  {#if red>0}<ellipse rx={77*Math.sqrt(red)} ry={18*Math.sqrt(red)} fill="#a24028" stroke="none" opacity={red*.92}/>{/if}
  {#if milk>0}
    <g clip-path="url(#{id}-surface)">
      <ellipse cx={-34*(1-milk)} rx={120*Math.sqrt(milk)} ry={23*Math.sqrt(milk)} fill="#fae9c8" stroke="none"/>
      <ellipse rx="81" ry="20.5" fill={curry} stroke="none" opacity={.22*milk+.40*broth+.38*ease(rub,.09,.92)+Number(step>13)*.38}/>
      {#if step===13}
        <g opacity={milk*(1-ease(rub,.05,.97))} fill="none" stroke-linecap="round">
          <path d="M-64 4 Q-41 -12 -10 -4 T38 -4 Q52 -9 63 -6 M-55 10 Q-34 2 -7 8 T48 6" stroke="#c76435" stroke-width="3.8"/>
          <path d="M-59 2 Q-32 -11 -7 -3 T44 -5" stroke="#ffedc8" stroke-width="2.9"/>
        </g>
      {/if}
    </g>
  {/if}
  {#if step>=8 && step<=13}
    {#each fondSites as s (s.i)}
      {@const hit=(s.x+1)*.34+.09}
      {@const lift=ease(rub,hit,hit+.17)}
      <path d="M-3.8 1 q-.9 -2.4 2.8 -3 l4.4 1 -1.1 2.1 -3.4 1Z" transform="translate({62*s.x+10*lift} {14*s.y-7*lift}) rotate({s.angle+42*lift})" fill="#79462c" stroke="none" opacity={(step===8?ease(p,.49,.92):1)*(1-.38*milk)*(1-lift)}/>
    {/each}
  {/if}
{/snippet}

{#snippet pasteMeasure(t:number,side:number)}
  {@const x=side*20}
  {@const drop=ease(t,.32,.49)}
  {@const spread=ease(t,.49,.99)}
  {@const leave=ease(t,.42,.69)}
  {#if t<.69}
    <g transform="translate({x+58*(1-ease(t,0,.23))+27*leave} {-44+6*ease(t,0,.23)-23*leave}) rotate({-41*ease(t,.20,.37)}) scale(.82)" opacity={1-leave}>
      {@render spoon()}
      {#if t<=.32}<g transform="translate(0 -3) scale(.62)">{@render paste()}</g>{/if}
    </g>
  {/if}
  {#if t>.32 && spread<1}
    <g transform="translate({x-6*drop+13*spread} {mix(-39,1,drop)}) rotate({-24*drop}) scale({.52+.66*spread} {.52-.33*spread})" opacity={1-spread}>{@render paste()}</g>
  {/if}
{/snippet}

{#snippet milkAndBroth()}
  {@const t=part(p,0,.38)}
  {@const q=part(p,.36,.69)}
  {@const tilt=ease(t,.04,.19)-ease(t,.73,.92)}
  {@const leave=ease(t,.78,1)}
  {@const head=ease(t,.17,.27)}
  {@const tail=ease(t,.69,.79)}
  {#if t<1}
    <g transform="translate({-47-40*leave} {-47-10*leave}) rotate({110*tilt}) scale(.92) translate(-19 0)" opacity={1-leave}>{@render tin('coconut',1-ease(t,.19,.72))}</g>
    {#if head>tail}<path d="M-47 -47 Q-37 -36 -32 0" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#fff3d4" stroke-width="6.4"/>{/if}
  {/if}
  {#if p>=.36 && q<1}{@render pour(q,42,-44,0,'#deb675',.83)}{/if}
  {#if rub>0 && rub<1}
    {@const reach=ease(rub,0,.09)-ease(rub,.87,1)}
    {@const along=ease(rub,.09,.81)}
    <g opacity={Math.min(1,reach*5)}><WoodenSpoon x={-60+122*along} y={-2+6*Math.sin(along*4*Math.PI)-30*(1-reach)} angle={22+22*along}/></g>
  {/if}
{/snippet}

{#snippet seasonSauce()}
  {@const fish=part(p,0,.39)}
  {@const sugar=part(p,.38,.73)}
  {@const flow=ease(fish,.23,.33)-ease(fish,.62,.74)}
  {#if fish<1}
    <g transform="translate(-91 -56) scale(.84)" opacity={1-ease(fish,.75,1)}>
      <path d="M-5 -20 h10 v10 q0 4 5 7 q4 2 4 8 v23 q-2 4 -14 4 t-14 -4 V6 q0 -6 5 -10 q4 -2 4 -6Z" fill="#a47342" stroke="#70503a" stroke-width="1.6"/>
      <rect x="-6" y="-24" width="12" height="7" rx="2" fill="#923e2f"/><path d="M-13 6 q12 3 26 0 v15 q-13 4 -26 0Z" fill="#e6d9ac" stroke="none"/>
      <path d="M-9 12 Q-2 6 4 12 L9 8 V17 L4 14 Q-3 20 -9 12Z" fill="#548888" stroke="none"/><circle cx="-5.8" cy="12" r=".9" fill="#f4edd7" stroke="none"/>
    </g>
    <g transform="translate({-18+22*ease(fish,.76,1)} {-38-19*ease(fish,.76,1)}) rotate({-34*ease(fish,.10,.26)}) scale(.87)" opacity={1-ease(fish,.74,1)}>{@render spoon()}<ellipse rx={11*(1-ease(fish,.24,.66))} ry={4.6*(1-ease(fish,.24,.66))} fill="#824d2e" stroke="none"/></g>
    {#if flow>0}<path d="M-26 -34 Q-25 -22 -23 2" stroke="#92562e" stroke-width={3.1*flow} fill="none"/>{/if}
  {/if}
  <path d="M-32 1 q9 -4 17 0 t17 0" fill="none" stroke="#93532b" stroke-width="3" opacity={ease(fish,.27,.68)*(1-ease(p,.58,.86))}/>
  {#if p>=.38}
    {#if sugar<1}<g transform="translate({27+27*ease(sugar,.75,1)} {-38-12*ease(sugar,.75,1)}) rotate({-38*ease(sugar,.12,.32)}) scale(.87)" opacity={1-ease(sugar,.75,1)}>{@render spoon()}</g>{/if}
    {#each crystals as s (s.i)}
      {@const fall=part(sugar,.18+.019*s.i,.50+.019*s.i)}
      {@const dissolve=ease(p,.72+s.i*.004,.91+s.i*.003)}
      {#if dissolve<1}<path d="m-1.9 -.8 2 -1.8 2.4 1.5 -.9 2.2 -2.7 .1Z" transform="translate({mix(26+s.x*9,19+s.x*12,fall)+swivel*5} {mix(-40+s.y*3,1+s.y*3,fall*fall)}) rotate({s.angle}) scale({1-dissolve})" fill={s.i%3?'#ae783e':'#d99d57'} stroke="#8f653e" stroke-width=".6"/>{/if}
    {/each}
  {/if}
{/snippet}

<defs><clipPath id="{id}-surface"><ellipse rx="80" ry="19.7"/></clipPath></defs>
<g transform="translate({hobX} {step===18?166:181}) scale({scale})">
  {#if off>0}<g opacity={off}>{@render burner(false)}</g>{/if}
  {#if off<1}<g transform="scale(1 {heat})" opacity={1-off}>{@render burner(true)}</g>{/if}
</g>
<g transform="translate({hobX+123*off} {(step===18?111:105)-17*Math.sin(off*Math.PI)}) scale({scale})">
  {@render base()}
  {#if step===7}<g transform="translate(-159 -120)">{@render oilBottle(p)}</g>{/if}
  {#if step===10 && p<.10}
    <g transform="translate({-118*ease(p,0,.1)} 0)">
      {@render plateAt(0,-1)}
      {#each meats as s (s.i)}{@const a=rest(s,-1)}<g transform="translate({a.x} {a.y}) rotate({s.angle*.56}) scale(.54)">{@render bite('chicken',s.i,1)}</g>{/each}
    </g>
  {/if}
  {#if step===9}{@render removeChicken()}{:else}{@render additions()}{/if}
  {#if step===8}{@render finishTurning()}
  {:else if step===12}
    {@render pasteMeasure(part(p,0,.49),-1)}
    {#if p>=.38}{@render pasteMeasure(part(p,.38,.91),1)}{/if}
  {:else if step===13}{@render milkAndBroth()}
  {:else if step===14}{@render seasonSauce()}{/if}
  {#if simmer>0}{@render bubbles(p,0,0,69,14,simmer)}{/if}
  {#if stir>0 && stir<1}
    {@const reach=ease(stir,0,.11)-ease(stir,.85,1)}
    {@const a=stir*4*Math.PI}
    <g opacity={Math.min(1,5*reach)}><WoodenSpoon x={34*Math.cos(a)+16*(1-reach)} y={8*Math.sin(a)-30*(1-reach)} angle={28+15*Math.cos(a)}/></g>
  {/if}
  {#if step===16 || (step===17 && p<.20)}
    {@const close=step===16?ease(p,.40,.60):1-ease(p,.01,.18)}
    {#if close>0}<g transform="translate({43*(1-close)} {-63*(1-close)-1.5}) rotate({-15*(1-close)}) scale(.84 .91)" opacity={Math.min(1,4*close)}>{@render lid()}</g>{/if}
    {#if step===16 && p>.62}<g opacity={ease(p,.62,.78)*.65}>{@render steam(56,-10,p)}</g>{/if}
  {/if}
</g>
{#if clocks[step] && p>=clocks[step][1]}
  {@const c=clocks[step]}
  <g opacity={ease(p,c[1],c[1]+.035)}>{@render timer(c[0],part(p,c[1],c[2]))}</g>
{/if}
