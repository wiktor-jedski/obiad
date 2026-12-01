<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, bowl, sieve, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { onion } from './EasyWhiteBeanSoupFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { olive } from './AjiFood.svelte';
  import { basin } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { point } from './MolassesBakedBeansFood.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { pepper, bulb, garlicFace, paper } from './SpanishStyleSlowCookedLambShoulderBeansFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const onions=[101,150], carrotRows=[91,111,131,151], pepperRows=[98,128,157];
  const onionEdges=[-30,-9,10,30], carrotEdges=[-2,33,66,100,141], pepperEdges=[-65,-38,-14,11,38,65];
  const olives=sites(13), peppers=sites(5);
</script>

{#snippet crossKnife(t:number,edges:number[],cx:number,scale:number,y0:number,y1:number)}
  {@const n=edges.length-2}
  {@const k=Math.min(n-1,Math.floor(t))}
  {@const f=t-k}
  {@const advance=ease(f,.89,1)}
  {@const x=mix(edges[k+1],edges[Math.min(k+2,n)],advance)}
  {@const y=y0+(y1-y0)*(part(f,.10,.65)-ease(f,.69,.88))}
  <ChefKnife transform="translate({cx+scale*x} {y}) rotate(-92) scale(.50) translate(48 22)"/>
{/snippet}

{#if step===9}
  {@const across=part(p,.035,.25)*2}
  {@const vertical=part(p,.29,.55)*2}
  {@const carrots=part(p,.60,.94)*3}
  <g transform="translate(0 -29) scale(1 1.28)">{@render board()}</g>
  {#each onions as y,i (y)}
    {@const apart=ease(across-i,.68,.90)}
    {#each [-1,1] as half (half)}
      {@const hit=.10+.55*(y+(half===1?22:0)+half*2.7*apart-72)/105}
      {@const count=Math.min(2,Math.max(0,Math.floor(vertical+1-hit)))}
      {#each onionEdges.slice(0,-1) as left,col (left)}
        {#if col<=count}
          {@const right=col===count?30:onionEdges[col+1]}
          {@const dx=-3.7*(ease(vertical,col+hit,col+hit+.19)+ease(vertical,col+1+hit,col+1+hit+.19))}
          <clipPath id="{id}-on-{i}-{half}-{col}"><rect x={left} y={half===1?0:-27} width={right-left} height="27"/></clipPath>
          <g transform="translate({97+dx} {y+half*2.7*apart})" clip-path="url(#{id}-on-{i}-{half}-{col})">
            {@render onion()}
            {#if apart>0}<path d="M-24 0Q-5 {half*3} 25 0M-22 {half*3}Q-4 {half*7} 23 {half*3}" stroke="#c6b383" stroke-width="1" opacity={apart} fill="none"/>{/if}
            {#if i===Math.floor(across) && across-i>.09 && across-i<.71}<path d="M-25 0h{52*part(across-i,.13,.65)}" stroke="#ad9d76" stroke-width="1.3"/>{/if}
          </g>
        {/if}
      {/each}
    {/each}
  {/each}
  {#each carrotRows as y,i (y)}
    {@const contact=.1+.55*(y+9-71)/100}
    {@const count=Math.min(3,Math.max(0,Math.floor(carrots+1-contact)))}
    {#each carrotEdges.slice(0,-1) as left,col (left)}
      {#if col<=count}
        {@const right=col===count?141:carrotEdges[col+1]}
        {@const dx=col<count?-4.5*(count-col-1+ease(carrots,count-1+contact,count-1+contact+.16)):0}
        <clipPath id="{id}-car-{i}-{col}"><rect x={left} y="-17" width={right-left} height="34"/></clipPath>
        <g transform="translate({153+dx} {y}) scale(.78 .66)" clip-path="url(#{id}-car-{i}-{col})">{@render carrot()}
          {#if col<count}<ellipse cx={right-1.6} rx="2.3" ry={3.5+right*.066} fill="#ffb867" stroke="#b8723b" stroke-width="1"/>{/if}
        </g>
      {/if}
    {/each}
  {/each}
  {#if p<.27}
    {@const k=Math.min(1,Math.floor(across))}
    {@const f=across-k}
    {@const next=ease(f,.78,1)}
    <g opacity={1-ease(p,.246,.27)}><ChefKnife transform="translate({mix(66+63*part(f,.09,.69),66,next)} {mix(onions[k],onions[Math.min(1,k+1)],next)-9*(1-ease(f,0,.09)+ease(f,.70,.81))}) rotate(174) scale(.47) translate(48 22)"/></g>
  {:else if p<.575}<g opacity={ease(p,.27,.29)-ease(p,.55,.575)}>{@render crossKnife(vertical,onionEdges,97,1,72,177)}</g>
  {:else if p<.98}<g opacity={ease(p,.575,.60)-ease(p,.94,.98)}>{@render crossKnife(carrots,carrotEdges,153,.78,71,171)}</g>{/if}
{:else if step===10}
  {@const cutting=part(p,.49,.73)}
  {@const separate=ease(p,.73,.96)}
  {@render board()}
  {#each [-1,1] as side (side)}
    {@const peel=ease(p,side===-1?.04:.19,side===-1?.31:.46)}
    <clipPath id="{id}-half-{side}"><rect x="-44" y={side===1?-44:0} width="88" height="44"/></clipPath>
    <g transform="translate({153+side*44*separate} {119-side*12*separate}) scale(1.09)">
      <g transform="skewX({side===1?-33*separate:0}) scale(1 {1-(side===1?.12:.23)*separate})" clip-path="url(#{id}-half-{side})">{@render bulb()}</g>
      {#if cutting>0 && separate===0 && side===1}<path d="M-36 0h{72*cutting}" stroke="#91816d" stroke-width="1.7"/>{/if}
      {#if separate>0}<g transform="scale(1 {separate*(side===1?.71:1)})">{@render garlicFace()}</g>{/if}
    </g>
    {#if peel<1 || p<.50}<g transform="translate({153+side*67*peel} {119-25*Math.sin(peel*Math.PI)+22*peel}) rotate({side*51*peel}) scale({1.09-.30*peel})" opacity={1-ease(p,.45,.5)}>{@render paper(side)}</g>{/if}
  {/each}
  {#if p>.45 && p<.80}<g opacity={ease(p,.45,.49)-ease(p,.73,.80)}><ChefKnife transform="translate({113+82*cutting} {119-12*(1-ease(p,.45,.49))-15*ease(p,.73,.80)}) rotate(174) scale(.70) translate(48 22)"/></g>{/if}
{:else if step===15}
  {@render basin()}
  <g transform="translate(161 119) scale(1.02)">{@render sieve()}</g>
  {#each [false,true] as black (black)}
    {@const t=black?part(p,.40,.96):part(p,.015,.56)}
    {@const dir=black?-1:1}
    {@const tilt=dir*39*(ease(t,.04,.30)-ease(t,.72,.93))}
    {@const off=ease(t,.73,1)}
    {@const x=(black?233:88)+dir*(17*ease(t,.02,.23)-98*off)}
    {@const y=65-5*ease(t,.02,.23)-28*off}
    {@const size=.57}
    {@const brink=point(x,y,size,tilt,dir*68,0)}
    {#if off<1}<g transform="translate({x} {y}) rotate({tilt}) scale({size})" opacity={1-off}>
      {@render bowl()}<ellipse rx={63*(1-ease(t,.23,.7))} ry={13*(1-ease(t,.23,.7))} fill={black?'#a79776':'#ca9377'} stroke="none"/>
    </g>{/if}
    {@render stream(brink[0],brink[1],black?176:146,119,black?'#bfb49a':'#d6a186',4.5,ease(t,.23,.30)-ease(t,.65,.76))}
    {#each black?olives:peppers as b (b.i)}
      {@const at=.31+.23*b.i/(black?olives.length:peppers.length)}
      {@const slip=ease(t,at-.14,at)}
      {@const fall=part(t,at,at+.18)}
      {@const start=point(x,y,size,tilt,mix(42*b.x,dir*68,slip),7*b.y*(1-slip))}
      <g transform="translate({mix(start[0],161+(black?18:-20)+b.x*28,fall)} {mix(start[1],119+b.y*6,fall*fall)}) rotate({b.angle+tilt*(1-fall)}) scale({black?.43+.13*fall:.24+.06*fall} {black?.40+.14*fall:.28+.09*fall})">{#if black}{@render olive()}{:else}{@render pepper()}{/if}</g>
    {/each}
    {#if t>.29 && t<.96}<g fill="none" stroke={black?'#bcb194':'#d0a489'} stroke-width="2.3" opacity={ease(t,.29,.38)-ease(t,.78,.96)}>{#each [-16,-4,9,21] as dx (dx)}<path d="M{161+dx} {152-Math.abs(dx)*.06}l{dx*.16} 23" stroke-dasharray="3 5" stroke-dashoffset={-t*82}/>{/each}</g>{/if}
  {/each}
{:else if step===16}
  {@const work=4*part(p,.04,.94)}
  {@render board()}
  {#each pepperRows as y,i (y)}
    {@const hit=.1+.55*(y+9-77)/96}
    {@const count=Math.min(4,Math.max(0,Math.floor(work+1-hit)))}
    {#each pepperEdges.slice(0,-1) as left,col (left)}
      {#if col<=count}
        {@const right=col===count?65:pepperEdges[col+1]}
        {@const shift=col<count?count-col-1+ease(work,count-1+hit,count-1+hit+.12):0}
        <clipPath id="{id}-pep-{i}-{col}"><rect x={left} y="-20" width={right-left} height="40"/></clipPath>
        <g transform="translate({172-5.8*shift} {y+Math.sin(col+i)*1.5*ease(shift,0,1)}) scale(1.30 .72)" clip-path="url(#{id}-pep-{i}-{col})">{@render pepper()}
          {#if col<count}<path d="M{right-1.2} -11q-2 8 .1 18" fill="none" stroke="#e98251" stroke-width="1.8"/>{/if}
        </g>
      {/if}
    {/each}
  {/each}
  {#if p<.99}<g opacity={1-ease(p,.94,.99)}>{@render crossKnife(work,pepperEdges,172,1.30,77,173)}</g>{/if}
{/if}
