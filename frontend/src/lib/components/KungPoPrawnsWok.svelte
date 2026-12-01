<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, wok } from './KitchenWok.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { timer } from './PadThai.svelte';
  import { plate } from './PierogiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { riceBed } from './CabbageRollFood.svelte';
  import { bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { prawn, bite, shrimp, crunchy, aromatics, slurry, sauce, transfer, tipped, type Lip } from './KungPoPrawnsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const bowlLip={x:113,y:78,r:71,s:.72}, plateLip={x:113,y:73,r:67,s:.77}, sauceLip={x:176,y:58,r:-71,s:.67};
  const bubbles=sites(14), tau=Math.PI*2;
  const rearCrunchy=crunchy.filter(b=>b.y<=4), frontCrunchy=crunchy.filter(b=>b.y>4);
  const rearFood=[...rearCrunchy,...aromatics];
  const load=$derived(step===9?part(p,.01,.40):step===11?part(p,.22,.59):step===12?part(p,.015,.42):part(p,.01,.40));
  const turn=$derived(step===9?part(p,.41,.88):step===11?part(p,.60,.94):step===12?part(p,.43,.92):0);
  const wave=$derived(Math.sin(tau*2*turn));
  const rock=$derived((step===9?6:step===11?8:0)*wave);
  const cook=$derived(step===9?.81*ease(p,.39,.87):step===13?.81+.19*ease(p,.59,.93):.81);
  const toast=$derived(step===11?ease(p,.62,.94):1);
  const saucing=$derived(step===13?part(p,.28,.66):0);
  const pool=$derived(ease(saucing,.25,.79));
  const lacquer=$derived(step===13?ease(p,.47,.86):0);
  const simmer=$derived(step===13?ease(p,.59,.73):0);

  function panRest(x:number,y:number){
    const a=rock*Math.PI/180, z=step===9||step===11?Math.max(0,-wave)*6:0;
    const u=x+5*wave, v=y-z+2*wave*Math.sin(x*.04);
    return {x:144+rock*.39+u*Math.cos(a)-v*Math.sin(a),y:120-Math.abs(rock)*.6+u*Math.sin(a)+v*Math.cos(a)};
  }
  function carry(t:number,x:number,y:number,plateX:number,k:number){
    const a=ease(t,.23,.61);
    return {x:mix(x,plateX+(k-1)*25,a),y:mix(y,143,a)-40*Math.sin(a*Math.PI)};
  }
</script>

{#snippet saucePool(amount:number,thick:number)}
  {#if amount>0}
    <g transform="translate({26*(1-amount)} {1+2*thick}) scale({Math.sqrt(amount)*(1-.065*thick)} {Math.sqrt(amount)*(1-.16*thick)})">
      <path d="M-74 0 C-72 -7 -50 -11 -27 -12 Q-8 -18 13 -14 Q34 -14 57 -10 C78 -8 83 2 65 7 Q44 12 22 12 Q2 18 -21 13 Q-45 14 -64 8 Q-77 5 -74 0Z" fill={thick>.55?'#884125':sauce} stroke="#713c28" stroke-width="1.2"/>
      <path d="M-61 -1 q9 -5 19 -5 M28 9 l9 -1 M53 -5 q7 0 11 2" stroke="#d78a55" stroke-width="1.8" fill="none"/>
    </g>
  {/if}
{/snippet}

{#snippet hotWok()}
  {@const heat=ease(p,.02,.32)}
  {@const oil=part(p,.29,.68)}
  {@const swirl=part(p,.63,.94)}
  {@const angle=9*Math.sin(tau*swirl)}
  {@render burner(.14+.86*heat)}
  <g transform="translate({144+angle*.65} {120-4*Math.sin(Math.PI*swirl)}) rotate({angle})">
    {@render wok(ease(oil,.22,.79))}
    <ellipse cx="15" cy="0" rx={8*ease(oil,.15,.37)} ry={2.2*ease(oil,.15,.37)} fill="#c6a55a" stroke="none" opacity={1-ease(oil,.40,.63)}/>
    {#if swirl>0 && swirl<1}<path d="M-56 2 Q-32 -11 -4 -6 T54 -4 M-29 7 q15 3 28 1" transform="translate({3*Math.sin(tau*swirl)} 0)" stroke="#f3d87c" stroke-width="2" fill="none" opacity={Math.sin(Math.PI*swirl)}/>{/if}
  </g>
  {#if heat>0}<g opacity={.28*heat}><g transform="translate(0 5)">{@render steam(141,88,p)}</g></g>{/if}
  {#if p>=.25 && oil<1}<g opacity={ease(p,.25,.30)}>{@render oilBottle(oil*.30)}</g>{/if}
{/snippet}

{#snippet panBits(bits:typeof crunchy, source:Lip, enter:number)}
  {#each bits as b (b.kind+b.i)}
    {@const end=panRest(b.x,b.y)}
    {@const pos=transfer(step===11?load:1,source,b.x*.75,b.y*.72,end.x,end.y,b.i)}
    <g transform="translate({pos.x} {pos.y}) rotate({b.a+pos.turn+wave*11}) scale({mix(source.s*.81,.82,pos.fall)})" opacity={enter}>{@render bite(b.kind,toast,lacquer)}</g>
  {/each}
{/snippet}

{#snippet frying()}
  {@const isPrawn=step===9 || step===13}
  {@const source=step===12 || step===13?plateLip:bowlLip}
  {@const enter=step===11?ease(p,.195,.23):1}
  {@const oil=part(p,0,.23)}
  {@render burner(step===13?1-.6*ease(p,.53,.70):1)}
  <g transform="translate({144+rock*.39} {120-Math.abs(rock)*.60}) rotate({rock})">
    {@render wok(step===11?.16+.84*ease(oil,.22,.75):1)}
    {#if step===11}<ellipse cx="15" rx={8*ease(oil,.15,.37)} ry={2.2*ease(oil,.15,.37)} fill="#c6a55a" stroke="none" opacity={1-ease(oil,.40,.63)}/>{/if}
    {@render saucePool(pool,simmer)}
  </g>
  {#if step===11 && oil<1}{@render oilBottle(oil*.30)}{/if}
  {#if load<1 && enter>0}
    <g transform={tipped(load,source)} opacity={enter*(1-ease(load,.81,1))}>
      {#if step===12 || step===13}{@render plate()}
      {:else}{@render bowl()}{#if step===9}<ellipse rx={57*(1-ease(load,.32,.78))} ry={10*(1-ease(load,.32,.78))} fill={slurry} stroke="none"/>{/if}{/if}
    </g>
  {/if}
  {#if step===13 && saucing>0 && saucing<1}
    {@const head=part(saucing,.18,.28)}
    {@const tail=part(saucing,.67,.78)}
    <g transform={tipped(saucing,sauceLip)} opacity={ease(saucing,0,.09)-ease(saucing,.81,1)}>
      {@render bowl()}<ellipse rx={57*(1-ease(saucing,.20,.72))} ry={11*(1-ease(saucing,.20,.72))} fill={sauce} stroke="none"/>
    </g>
    {#if head>tail}<path d="M176 58 Q169 78 170 121" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={sauce} stroke-width="5.1"/>{/if}
  {/if}
  {#if step>=11 && enter>0}
    {@render panBits(step===13?rearCrunchy:crunchy,source,enter)}
  {/if}
  {#if step>=12}
    {#each aromatics as b (b.i)}
      {@const end=panRest(b.x,b.y)}
      {@const srcX=(b.kind==='garlic'?20:-20)+b.x*.24}
      {@const pos=transfer(step===12?load:1,source,srcX,b.y*.48,end.x,end.y,b.i%6)}
      <g transform="translate({pos.x} {pos.y}) rotate({b.a+pos.turn+wave*15}) scale({mix(.78,1,pos.fall)})">{@render bite(b.kind,1,lacquer)}</g>
    {/each}
  {/if}
  {#if isPrawn}
    {#each shrimp as s,i (s)}
      {@const end=panRest(s[0],s[1])}
      {@const pos=transfer(load,source,s[0]*.96,s[1]*.98,end.x,end.y,i)}
      <g transform="translate({pos.x} {pos.y}) rotate({s[2]+pos.turn+wave*16}) scale({mix(.40,.58,pos.fall)} {mix(.45,.66,pos.fall)})">{@render prawn(.71+.29*ease(cook,.10,.76),cook,1,lacquer)}</g>
    {/each}
  {/if}
  {#if step===13}{@render panBits(frontCrunchy,source,enter)}{/if}
  {#if turn>0 && turn<1}
    {@const dip=ease(turn,0,.10)-ease(turn,.90,1)}
    <g opacity={Math.min(1,dip*2.7)}><WoodenSpoon x={144+48*Math.cos(tau*2*turn)+16*(1-dip)} y={117+9*wave-43*(1-dip)} angle={24+14*Math.cos(tau*2*turn)}/></g>
  {/if}
  {#if simmer>0}
    {#each bubbles as b (b.i)}
      {@const pulse=(part(p,.59,1)*2.1+b.i*.37)%1}
      <ellipse cx={144+67*b.x} cy={120+13*b.y-pulse} rx={1+2.5*pulse} ry={.5+1.1*pulse} fill="none" stroke="#edac74" stroke-width="1.2" opacity={simmer*(1-pulse)}/>
    {/each}
    <g opacity={simmer*.66}>{@render steam(140,90,p)}</g>
  {/if}
  {#if step>=11 && p>.59}<g opacity={ease(p,.59,.68)}>{@render timer(step===12?'1 min':'2 min',part(p,.61,.97))}</g>{/if}
{/snippet}

{#snippet liftPrawns()}
  {@const frame=ease(p,.015,.20)}
  {@const scale=mix(1,.70,frame)}
  {@const cx=mix(144,89,frame)}
  {@const cy=mix(120,103,frame)}
  {@const px=mix(410,234,frame)}
  {@const clock=3*part(p,.20,.94)}
  {@const k=Math.min(2,Math.floor(clock))}
  {@const f=clock-k}
  {@const sx=cx+shrimp[k][0]*scale}
  {@const track=carry(f,sx,cy,px,k)}
  {@const back=ease(f,.73,1)}
  {@const spoonX=mix(track.x,k===2?312:cx+shrimp[k+1][0]*scale,back)}
  {@const spoonY=mix(track.y,cy-18,back)-18*(1-ease(f,0,.14))-22*Math.sin(Math.PI*back)}
  <g transform="translate({cx} {cy}) scale({scale}) translate(-144 -120)">{@render burner(.87)}<g transform="translate(144 120)">{@render wok(mix(1,.25,frame))}</g></g>
  <g transform="translate({px} 146) scale(.99 1.12)">{@render plate()}</g>
  {#if frame>0 && clock<3}<g transform="translate({spoonX} {spoonY}) rotate({-10*ease(f,.59,.74)}) scale(.79)" opacity={frame*(k===2?1-back:1)}>{@render slotted()}</g>{/if}
  {#each shrimp as s,i (s)}
    {@const group=i%3}
    {@const row=i<3?0:1}
    {@const t=part(clock-group)}
    {@const gather=ease(t,.12,.23)}
    {@const drop=ease(t,.61,.77)}
    {@const lifted=carry(t,cx+shrimp[group][0]*scale,cy,px,group)}
    {@const x=mix(lifted.x+mix((s[0]-shrimp[group][0])*scale,(row?5:-5),gather),px+s[0]*.70,drop)}
    {@const y=mix(lifted.y+mix(s[1]*scale,(row?1:-5),gather),146+s[1]*.97,drop)}
    <g transform="translate({x} {y}) rotate({s[2]-10*gather*(1-drop)}) scale({.58*mix(scale,.9,drop)} {.66*mix(scale,.93,drop)})">{@render prawn(1,.81)}</g>
  {/each}
{/snippet}

{#snippet plateBits(bits:typeof crunchy, load:number, c:Lip, py:number, size:number)}
  {#each bits as b (b.kind+b.i)}
    {@const pos=transfer(load,c,b.x,b.y,155+(32+b.x*.65)*size,py+(b.y*1.03)*size,b.i%7)}
    <g transform="translate({pos.x} {pos.y}) rotate({b.a+pos.turn}) scale({(b.kind==='ginger'||b.kind==='garlic'?1:.82)*mix(c.s,size,pos.fall)})">{@render bite(b.kind,1,1)}</g>
  {/each}
{/snippet}

{#snippet serve()}
  {@const raise=ease(p,.015,.22)}
  {@const load=part(p,.22,.81)}
  {@const gone=ease(p,.80,.96)}
  {@const present=ease(p,.80,.97)}
  {@const c:Lip={x:mix(50,166,raise)+92*gone,y:mix(120,112,raise)-100*gone,r:-94,s:mix(1,.55,raise)}}
  {@const py=mix(238,149,raise)-18*present}
  {@const size=1+.13*present}
  {@const head=part(load,.26,.38)}
  {@const tail=part(load,.68,.81)}
  {@const amount=ease(load,.34,.81)}
  {@const landingX=155+(32+26*(1-amount)*.64)*size}
  <g opacity={1-raise}>{@render burner(.40)}</g>
  <g transform="translate(155 {py}) scale({size})">
    <g transform="scale(1.47 1.49)">{@render plate()}</g>
    <g transform="translate(-44 -6)">
      <path d="M-39 3 Q-41 -2 -36 -7 Q-31 -16 -22 -16 Q-12 -24 -2 -21 Q7 -25 17 -18 Q27 -19 33 -10 Q43 -4 39 4 Q32 12 6 13 Q-24 15 -35 8Z" fill="#f2ead4" stroke="#baaf94" stroke-width="1.3"/>
      <g transform="translate(0 -3) scale(.70 1.1)">{@render riceBed(1)}</g>
    </g>
    <g transform="translate(32 1) scale(.64 .98)">{@render saucePool(amount,1)}</g>
  </g>
  {#if gone<1}<g transform={tipped(load,c)} opacity={1-gone}>
    {@render wok(.16)}
    <g transform="translate({-94*amount} 0) scale({1-amount} {Math.sqrt(1-amount)})">{@render saucePool(1,1)}</g>
    {#if load>.22 && load<.80}<path d="M{-62-32*amount} {2*(1-amount)} Q-85 2 -94 0" fill="none" stroke={sauce} stroke-width={5*(ease(load,.22,.28)-ease(load,.68,.80))}/>{/if}
  </g>{/if}
  {#if head>tail}<path d="M{c.x} {c.y} Q{c.x+4} {c.y+20} {landingX} {py+3}" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke={sauce} stroke-width="5.4"/>{/if}
  {@render plateBits(rearFood,load,c,py,size)}
  {#each shrimp as s,i (s)}
    {@const pos=transfer(load,c,s[0],s[1],155+(32+s[0]*.72)*size,py+(s[1]*1.18-2)*size,i)}
    <g transform="translate({pos.x} {pos.y}) rotate({s[2]+pos.turn}) scale({.58*mix(c.s,size,pos.fall)} {.66*mix(c.s,size,pos.fall)})">{@render prawn(1,1,1,1)}</g>
  {/each}
  {@render plateBits(frontCrunchy,load,c,py,size)}
  {#if present>0}<g opacity={.6*present}>{@render steam(182,py-17,p)}</g>{/if}
{/snippet}

{#if step===8}{@render hotWok()}
{:else if step===10}{@render liftPrawns()}
{:else if step===9 || (step>=11 && step<=13)}{@render frying()}
{:else if step===14}{@render serve()}{/if}
