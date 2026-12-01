<svelte:options namespace="svg" />
<script module lang="ts">
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { carrot, carrotShape } from './BeefStewFood.svelte';
  export { shred };
</script>
<script lang="ts">
  import { peeler } from './BeefStewTools.svelte';
  import BoxGrater from './BoxGrater.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const roots=[{x:116,y:101,r:51},{x:114,y:137,r:51},{x:226,y:122,r:26}];
  const beet='M-22 -8 Q-22 -20 -10 -21 Q-3 -23 2 -19 Q15 -24 22 -12 Q29 1 17 15 Q10 23 5 23 Q2 30 7 31 Q0 32 -1 24 Q-14 21 -20 11 Q-27 2 -22 -8Z';
  const curls=Array.from({length:18},(_,i)=>({i,dx:Math.cos(i*2.4)*Math.sqrt((i+.5)/18),dy:Math.sin(i*2.4)*Math.sqrt((i+.5)/18)}));
</script>

{#snippet root(k:number,skin:boolean)}
  {#if k<2}<g transform="translate(-50 0) scale(.71 .78)">
    {@render carrot()}
    {#if skin}<path d={carrotShape} fill="#c58348" stroke="#936338" stroke-width="1.7"/><path d="M14 1 q60 -12 107 -11 m-52 7 -2 5 m33 -8 -2 7 m15 2 -2 5" fill="none" stroke="#dbac75" stroke-width="2.3"/>{/if}
  </g>
  {:else}
    <path d={beet} fill={skin?'#74444b':'#a32e55'} stroke={skin?'#54363b':'#79233f'} stroke-width="1.6"/>
    <path d="M-16 -5 Q-17 -13 -10 -15 M-18 2 q1 7 6 10 M12 11 q6 -5 7 -12" fill="none" stroke={skin?'#956769':'#dc6786'} stroke-width="2.4"/>
    <path d="M-8 -18 q8 4 15 -.5 l2 -4 -4 -.2 -.5 3 -3 -.5 -1 -4 -4 .6 1 3 -4 -1Z" fill="#844951" stroke="#653a42" stroke-width="1.2"/>
  {/if}
{/snippet}
{#snippet shred(k:number,i:number,dressed=0)}
  {@const base=k===2?`hsl(339 52% ${32+22*dressed+i%4*2}%)`:`hsl(27 84% ${51+16*dressed+i%3*3}%)`}
  <path d={i%2?'M-10 2 Q-5 3 -1 -1 Q4 -4 10 -3':'M-9 -2 Q-5 -3 1 0 Q5 3 10 1'} fill="none" stroke={base} stroke-width="3.4"/>
  <path d={i%2?'M-8 1.5 Q-4 2 -1 -1':'M-8 -2 Q-4 -3 .4 -.2'} fill="none" stroke={k===2?'#da7c98':'#ffd09a'} stroke-width=".9"/>
{/snippet}

{#if step===8}
  {@const time=6*part(p,.035,.94)}
  {@render board()}
  {#each roots as s,k (s)}
    <g transform="translate({s.x} {s.y})">
      {@render root(k,false)}
      <mask id="{id}-skin{k}" x="-54" y="-35" width="110" height="72" maskUnits="userSpaceOnUse">
        <rect x="-54" y="-35" width="110" height="72" fill="white" stroke="none"/>
        {#each [0,1] as band (band)}
          {@const pull=ease(time-2*k-band,.2,.79)}
          <rect x={-s.r-2} y={band?0:-35} width={(2*s.r+4)*pull} height="38" fill="black" stroke="none"/>
        {/each}
      </mask>
      <g mask="url(#{id}-skin{k})">{@render root(k,true)}</g>
    </g>
  {/each}
  {#each [0,1,2,3,4,5] as j (j)}
    {@const s=roots[Math.floor(j/2)]}
    {@const t=time-j}
    {@const pull=ease(t,.20,.79)}
    {@const fall=ease(t,.68,.99)}
    {@const side=j%2?1:-1}
    {@const x=mix(s.x-s.r,s.x+s.r,pull)}
    {@const y=s.y+side*(j<4?2+5*pull:3+8*Math.sin(Math.PI*pull))}
    {#if pull>0}<g transform="translate({mix(x,s.x+12+side*22,fall)} {mix(y+2,s.y+(j<4?16:31)+side*2,fall)}) scale({Math.min(1,pull*2.8)} {Math.min(1,pull*2.8)})">
      <path d="M0 0 Q-6 7 -15 5 T-28 8 Q-32 13 -25 12" stroke={j<4?'#a56b36':'#6f3e49'} stroke-width="3.5" fill="none"/>
      <path d="M-3 2 q-5 5 -11 4 t-9 0" stroke={j<4?'#e1a266':'#a66878'} stroke-width="1.45" fill="none"/>
    </g>{/if}
    {#if t>=0 && t<1}<g transform="translate({x} {y-2-20*(1-ease(t,0,.2))-24*ease(t,.81,1)}) rotate({68+6*pull}) scale(.83)" opacity={1-ease(t,.85,1)}>{@render peeler()}</g>{/if}
  {/each}
{:else if step===9}
  {@const clock=3*part(p,.025,.94)}
  <g transform="translate(0 11) scale(1 .97)">{@render board()}</g>
  <BoxGrater/>
  {#each roots as s,k (s)}
    {@const t=part(clock-k)}
    {@const reach=ease(t,0,.18)}
    {@const run=3*part(t,.18,.96)}
    {@const stroke=Math.min(2,Math.floor(run))}
    {@const f=run-stroke}
    {@const down=ease(f,.04,.62)}
    {@const pos=down-ease(f,.68,1)}
    {@const consumed=(stroke+down)/3}
    {@const contactX=176-17*pos}
    {@const x=mix(89+k*1.6+s.r*.78,contactX,reach)}
    {@const y=mix(88+29*k,62+62*pos,reach)-19*Math.sin(Math.PI*reach)}
    {#if consumed<1}
      <clipPath id="{id}-front{k}"><rect x="-115" y="-44" width="115" height="86"/></clipPath>
      <g transform="translate({x} {y}) rotate({-9+10*pos}) scale(.78)" clip-path="url(#{id}-front{k})">
        <g transform="translate({mix(-s.r-1,s.r+1,consumed)} 0)">{@render root(k,false)}</g>
      </g>
    {/if}
    {#each curls as c (c.i)}
      {@const at=Math.floor(c.i/6)+.14+.073*(c.i%6)}
      {@const drop=part(run,at,at+.39)}
      {@const from=176-17*ease(at%1,.04,.62)}
      {#if drop>0}<g transform="translate({mix(from,145+k*15+38*c.dx,drop)} {mix(62+62*ease(at%1,.04,.62),157+8*c.dy-2.6*k,drop*drop)}) rotate({mix(66,62*c.dx,drop)}) scale(.80)">{@render shred(k,c.i)}</g>{/if}
    {/each}
  {/each}
{/if}
