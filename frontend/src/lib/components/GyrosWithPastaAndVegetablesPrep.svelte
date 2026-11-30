<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import PorkPrep from './PaprikaCreamPorkStewPrep.svelte';
  import { garlicMash } from './PaprikaCreamPorkStewFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { bite, chickenStrip, onionMoon, chicken, onion, meat, bowlScale, centers, edges, spoonfuls, spice, type Bit } from './GyrosWithPastaAndVegetablesFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const grains=sites(24);
  const moonEdges=[0,12,25,38,51,64,76];
  const membrane='M99 117 Q102 104 118 98 Q148 87 174 106 L170 107 Q145 96 121 103 Q109 106 103 119Z';
  const bx=(b:Bit)=>49*b.x;
  const by=(b:Bit)=>10*b.y-1;
</script>

{#snippet filling(bits:Bit[],coat=0,toss=0)}
  {#each bits as b (b.key)}
    {@const flip=Math.sin(toss*Math.PI)*Math.sin(toss*4*Math.PI+b.i*.5)}
    {@const lift=Math.sin(toss*Math.PI*2)**2}
    <g transform="translate({bx(b)+7*flip} {by(b)-(9+(b.i%4)*4)*lift}) rotate({b.angle*.64+flip*18}) scale({bowlScale(b)})">{@render bite(b,id,coat,0,0)}</g>
  {/each}
{/snippet}

{#snippet trimming()}
  {@const trim=ease(p,.018,.156)}
  {@const scrap=ease(p,.156,.23)}
  {@const clock=4*part(p,.235,.716)}
  {@const k=Math.min(3,Math.floor(clock))}
  {@const f=clock-k}
  {@const transfer=part(p,.73,.975)}
  <g transform="translate(-15 4) scale(.73 .98)">
    <path d="M56 77 H263 Q270 77 272 85 L293 156 Q297 170 283 170 H38 Q25 170 29 157 L48 84 Q50 77 56 77Z" fill="#995c57" />
    <path d="M57 83 H260 Q264 83 266 89 L286 154 Q288 162 279 162 H42 Q35 162 37 155 L55 87Z" fill="#cb9583" stroke="#985f55" stroke-width="1.5" />
    <rect x="255" y="146" width="18" height="6" rx="3" fill="#784c44" stroke="none" />
  </g>
  <g transform="translate(240 131) scale(.86 .82)">{@render bowl()}</g>
  {#each chicken as b (b.key)}
    {@const i=b.i}
    {@const c=centers[i]}
    {@const release=ease(clock,Math.min(i,3)+.70,Math.min(i,3)+.96)}
    {@const fly=ease(transfer,i*.108,.52+i*.108)}
    {@const x=c[0]-37}
    {@const y=c[1]-1-(4-i)*3.25*release}
    <g transform="translate({mix(x,240+.86*bx(b),fly)} {mix(y,131+.82*by(b),fly)-32*Math.sin(fly*Math.PI)}) rotate({b.angle*.64*fly}) scale({mix(1,.86*.60*bowlScale(b),fly)} {mix(1,.82*.77*bowlScale(b),fly)})">
      {@render chickenStrip(id,i)}
    </g>
  {/each}
  {#if p<.232}
    {@const edge=98+79*trim}
    <g transform="translate(-37 -1)">
      <clipPath id="{id}-attached"><rect x={edge} y="84" width="84" height="42" /></clipPath>
      <clipPath id="{id}-loose"><rect x="96" y="84" width={edge-96} height="42" /></clipPath>
      <path d={membrane} fill="#f2ddd0" stroke="#b69989" stroke-width="1.1" clip-path="url(#{id}-attached)" />
      <g transform="translate({-22*scrap} {-6*trim-22*scrap}) rotate({-5*trim} {edge} 102)" opacity={1-scrap}><path d={membrane} fill="#f2ddd0" stroke="#b69989" stroke-width="1.1" clip-path="url(#{id}-loose)" /></g>
      <g opacity={1-scrap}><ChefKnife transform={`translate(${edge} ${117-13*trim-10*Math.sin(trim*Math.PI)-18*(1-ease(p,0,.018))}) scale(-.53 .53) translate(48 22)`} /></g>
    </g>
  {:else if p<.735}
    {@const draw=ease(f,.08,.70)}
    {@const bladeY=edges[k+1]-1}
    {@const left=[97,95,95,101][k]}
    {@const right=[175,191,203,212][k]}
    <g opacity={1-ease(p,.709,.735)}><ChefKnife transform={`translate(${mix(left,right,draw)-37} ${bladeY-23*(1-ease(f,0,.09))-26*ease(f,.72,.92)}) scale(-.53 .53) translate(48 22)`} /></g>
  {:else if transfer>0 && transfer<.95}
    <g opacity={Math.sin(transfer*Math.PI)}><ChefKnife transform={`translate(${153+53*transfer} ${147-25*Math.sin(transfer*Math.PI)}) rotate(-4) scale(.55)`} /></g>
  {/if}
{/snippet}

{#snippet onions()}
  {@const gather=part(p,.70,.97)}
  <g transform="translate(240 131) scale(.86 .82)">{@render bowl()}{@render filling(chicken)}</g>
  {#if p<.70}
    <g transform="translate(-18 2) scale(.73 .92)"><PorkPrep step={12} progress={part(p,0,.70)} /></g>
  {:else}
    <g transform="translate(-18 2) scale(.73 .92) translate(13 23) scale(.92)">{@render board()}</g>
    {#each onion as b (b.key)}
      {@const c=b.i%6}
      {@const h=Math.floor(b.i/6)}
      {@const fly=ease(gather,b.i*.038,.50+b.i*.038)}
      {@const size=.62+.38*Math.sin((moonEdges[c]+moonEdges[c+1])/152*Math.PI)}
      {@const sx=-8.51+.6716*(76+106*h-21+18*c)}
      {@const sy=23.16+.8464*(137+(c%2 ? 11 : -2))}
      <g transform="translate({mix(sx,240+.86*bx(b),fly)} {mix(sy,131+.82*by(b),fly)-24*Math.sin(fly*Math.PI)}) rotate({mix(-9+c%3*8,b.angle*.64,fly)}) scale({mix(.6716*size,.86*.65*bowlScale(b),fly)} {mix(.8464*size,.82*.48*bowlScale(b),fly)})">{@render onionMoon()}</g>
    {/each}
    {#if gather>0 && gather<.99}<g opacity={Math.sin(gather*Math.PI)}><ChefKnife transform={`translate(${120+87*gather} ${151-23*Math.sin(gather*Math.PI)}) rotate(-6) scale(.6)`} /></g>{/if}
  {/if}
{/snippet}

{#snippet clove()}
  {@const peel=ease(p,.035,.275)}
  {@const insert=ease(p,.31,.48)}
  {@const press=part(p,.48,.89)}
  {@const depart=ease(p,.88,.98)}
  <g transform="translate(-9 2) scale(.67 .99)">{@render board()}</g>
  <g transform="translate(240 131) scale(.86 .82)">{@render bowl()}{@render filling(meat)}</g>
  <g transform="translate(98 128)">
    {#if p<.48}<g transform="translate({106*insert} {-65*insert-18*Math.sin(insert*Math.PI)}) rotate({-14*insert}) scale({mix(1.45,.35,insert)})">{@render garlic()}</g>{/if}
    {#each [-1,1] as side (side)}
      {@const lift=ease(peel,side<0 ? 0 : .28,side<0 ? .7 : 1)}
      <g transform="translate({side*(34*lift+17*insert)} {3*lift-9*Math.sin(lift*Math.PI)}) rotate({side*37*lift}) scale(1.45 {1.45-.85*lift})" opacity={1-insert}>
        <path d={side<0?'M9 -26 Q1 -16 -9 -12 Q-20 -5 -14 5 Q-11 10 -3 9 Q-12 0 1 -12Z':'M9 -26 Q19 -15 13 -2 Q8 10 -5 10 Q-11 5 -5 -4 Q1 -10 9 -26Z'} fill={side<0?'#c29882':'#d7b299'} stroke="#aa826c" stroke-width="1.1" />
        <path d={side<0?'M-10 3 Q-12 -6 -3 -12':'M1 4 Q10 -4 10 -17'} fill="none" stroke="#f1d8be" stroke-width="1.1" />
      </g>
    {/each}
  </g>
  {#if p<.31}<g opacity={1-ease(p,.275,.31)}><ChefKnife transform={`translate(${97+28*peel} ${99+19*peel}) rotate(-36) scale(.51) translate(48 22)`} /></g>{/if}
  {#if p>.30 && depart<1}
    <g transform="translate(240 {80-8*depart}) scale(.67) translate(-145 -80)" opacity={ease(p,.30,.39)*(1-depart)}>
      <!-- Isolate the approved press and its first load; its original recipe uses two cloves. -->
      <clipPath id="{id}-press"><rect x={p<.48 ? 117 : 76} y="-12" width="155" height="135" /><rect x="228" y="-12" width="31" height="130" /></clipPath>
      <g clip-path="url(#{id}-press)"><PorkPrep step={8} progress={press*.49} /></g>
    </g>
  {/if}
  {#each [-6,-2,3,7] as dx,i (dx)}
    {@const fall=part(press,.56+i*.025,.81+i*.025)}
    {#if fall>0 && fall<1}<ellipse cx={240+dx} cy={105+26*fall*fall} rx="1.55" ry="2.3" fill="#f7e4b7" stroke="#bfa169" stroke-width=".7" />{/if}
  {/each}
  {@const crushed=ease(press,.76,.9)}
  {#if crushed>0}<g transform="translate(242 129) scale({.78*crushed})">{@render garlicMash()}</g>{/if}
{/snippet}

{#snippet marinade()}
  {@const center=240-77*ease(p,0,.09)+52*ease(p,.88,.98)}
  {@const toss=part(p,.58,.87)}
  {@const bounce=Math.sin(toss*Math.PI*2)**2}
  {@const dust=part(p,.08,.32)}
  {@const oil=part(p,.32,.56)}
  {@const coat=ease(toss,.04,.89)}
  <g transform="translate({center+3*Math.sin(toss*4*Math.PI)} {131-6*bounce}) rotate({-5*Math.sin(toss*4*Math.PI)}) scale(.86 .82)">
    {@render bowl()}{@render filling(meat,coat,toss)}
    <g transform="translate(2 -2) scale({.88*(1-coat)})">{@render garlicMash()}</g>
    {#each grains as g (g.i)}
      {@const fall=ease(dust*2,Math.floor(g.i/12)+.40+(g.i%12)*.015,Math.floor(g.i/12)+.61+(g.i%12)*.012)}
      <ellipse cx={(g.i<12 ? -14 : 6)+11*g.x} cy={-2+3.4*g.y} rx={2.2*fall} ry={1.4*fall} opacity={1-coat} fill={spice[g.i%4]} stroke="none" />
    {/each}
    <path d="M-24 0 q10 -4 18 -1 t17 -2 q8 -1 11 -3" fill="none" stroke="#e9bb54" stroke-width="3.2" opacity={ease(oil,.18,.74)*(1-coat)} />
  </g>
  {#if p>=.08 && p<.32}{@render spoonfuls(dust,center,130,false)}{/if}
  {#if p>=.32 && p<.56}{@render spoonfuls(oil,center,130,true)}{/if}
{/snippet}

{#if step===1}{@render trimming()}{:else if step===2}{@render onions()}{:else if step===3}{@render clove()}{:else if step===4}{@render marinade()}{/if}
