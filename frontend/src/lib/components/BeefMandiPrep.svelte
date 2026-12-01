<svelte:options namespace="svg" />
<script lang="ts">
  import BeefStewPrep from './BeefStewPrep.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import Slices from './GratinPitaSlices.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { board, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { whole, tomato } from './RatatouilleFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const halves=[[105,98],[221,98],[105,148],[221,148]];
  const garlic=[[-27,1],[-13,-5],[0,4],[14,-5],[28,3]];
  const stations=[[99,101],[212,99],[158,143]];
  const particles=sites(44);
  const cellColumns=[0,1,2,3,4,5,6,7];
  const rows=[0,1,2];
  const xBeef=[85.5,123.5,160.5,197.5,234];
</script>

{#snippet season(t:number,gold:boolean)}
  {@const sweep=part(t,.11,.80)}
  {@const x=85+150*sweep}
  {@const y=55+9*Math.sin(2*Math.PI*sweep)}
  {#if t>0 && t<1}
    <g transform="translate({x+3*Math.sin(t*47)} {y}) rotate({-27-13*Math.sin(t*29)}) scale(.71)" opacity={ease(t,0,.08)-ease(t,.82,1)}>
      {@render spoon()}<ellipse rx={12*(1-sweep)} ry={4.5*(1-sweep)} transform="rotate(-20)" fill={gold?'#e1a227':'#fff3d4'} stroke="none" />
    </g>
  {/if}
  {#each particles as s (s.i)}
    {@const col=s.i%5}
    {@const row=Math.floor(s.i/5)%2}
    {@const start=.11+.163*col+.032*((s.i*7)%5)/4}
    {@const fall=ease(t,start,start+.18)}
    {#if fall>0}
      <path d={gold?'M-1.6 -.8 l2.5 -.2 1 1.4 -2.7 .6Z':'m-1 0 1.2 -1.3 1.2 1.2 -1.3 1Z'} fill={gold?'#e7a532':'#fff2d6'} stroke="none" transform="translate({mix(85+150*part(start,.11,.80),xBeef[col]+s.x*12,fall)} {mix(55+9*Math.sin(2*Math.PI*part(start,.11,.80)),(row?134:95)-4+5*s.y+(gold?0:1),fall*fall)}) rotate({s.angle})" />
    {/if}
  {/each}
{/snippet}
{#snippet half()}<g transform="translate(-40 13) scale(1.075 .7)">{@render onionHalf()}</g>{/snippet}
{#snippet crescent(i:number)}
  <path d="M-6 -19 Q8 -15 10 -2 Q11 9 -5 19 Q1 11 2 3 Q3 -8 -6 -19Z" fill="#fff0c8" stroke="#b59b71" stroke-width="1.5"/><path d="M-1 -13 Q13 1 -2 14" fill="none" stroke="#d7be92" stroke-width="1.4" />
{/snippet}
{#snippet produce(kind:number)}
  {#if kind===0}
    {#each garlic as xy,i (xy)}<g transform="translate({xy[0]} {xy[1]}) rotate({i%2?16:-19}) scale(.32 .36)">{@render whole('garlic')}</g>{/each}
  {:else if kind===1}
    {#each [-7,6] as y,i (y)}<g transform="translate(0 {y}) rotate({i?-4:4})">
      <path d="M-32 -2 Q-32 -8 -20 -6 C-5 -3 8 3 35 -5 Q23 6 8 7 Q-10 7 -26 2Z" fill="#558344" stroke="#3f643a" stroke-width="1.3"/><path d="M-27 -3 Q-19 -5 -11 -1 M-3 2 q13 3 23 -1" fill="none" stroke="#a4be73" stroke-width="1.4"/>
    </g>{/each}
  {:else}<g transform="scale(1.14 .84)">{@render tomato(0)}</g>{/if}
{/snippet}

<!-- Score across the food first. Each subsequent cross-cut releases only the cells already reached by the blade. -->
{#snippet chop(kind:number,t:number,active:boolean)}
  {@const score=2*part(t,.015,.29)}
  {@const clock=7*part(t,.31,.94)}
  {@const pass=Math.min(6,Math.floor(clock))}
  {@const phase=clock-pass}
  {@const rb=kind===2?[-23,-7,7,23]:[-17,-4,4,17]}
  <defs><g id="{id}-whole-{kind}">{@render produce(kind)}</g></defs>
  {#each rows as row (row)}
    {@const contact=.26+row*.16}
    {@const done=Math.min(7,Math.floor(clock+1-contact))}
    {@const dy=row===0?-2*ease(score,.88,1):row===2?2*ease(score,1.88,2):0}
    {#if done<7}
      <clipPath id="{id}-rest-{kind}-{row}"><rect x={-40+10*done} y={rb[row]} width={80-10*done} height={rb[row+1]-rb[row]}/></clipPath>
      <g transform="translate(0 {dy})"><use href="#{id}-whole-{kind}" clip-path="url(#{id}-rest-{kind}-{row})"/></g>
    {/if}
    {#each cellColumns as c (c)}
      {#if c<done || done===7}
        {@const free=ease(clock,Math.min(c,6)+contact,Math.min(c,6)+contact+.22)}
        {@const x=-35+10*c}
        {@const y=(rb[row]+rb[row+1])/2}
        {@const turn=((c*17+row*23)%49-24)*free}
        <clipPath id="{id}-bit-{kind}-{row}-{c}"><rect x={-40+10*c} y={rb[row]} width="10" height={rb[row+1]-rb[row]}/></clipPath>
        <g transform="translate({c===7?4*free:-(Math.max(0,done-1-c)+free)*3.1} {dy+((row-1)*4.5+(c%3-1)*2.8)*free}) rotate({turn} {x} {y})">
          <use href="#{id}-whole-{kind}" clip-path="url(#{id}-bit-{kind}-{row}-{c})"/>
          {#if kind===2 && Math.abs(x)<21}
            <path d="M-3 -2 q2 -2 5 -1 m-3 3 2 -1" transform="translate({x} {y})" stroke="#f4b276" stroke-width="1.6" fill="none" opacity={free}/>
          {/if}
        </g>
      {/if}
    {/each}
  {/each}
  {#if active && t<.29}
    {@const n=Math.min(1,Math.floor(score))}
    {@const f=score-n}
    <ChefKnife transform={`translate(${mix(-39,38,ease(f,.07,.87))} ${rb[n+1]-8*(1-ease(f,0,.10))-10*ease(f,.88,1)}) scale(-.41 .41) translate(48 22)`} />
  {:else if active && t<.99}
    {@const tipY=mix(rb[0]-7,rb[3]+3,part(phase,.08,.61))-32*ease(phase,.62,.82)}
    <g opacity={1-ease(t,.94,.99)}><ChefKnife transform={`translate(${-30+10*(pass+ease(phase,.82,1))} ${tipY}) rotate(-106) scale(.51) translate(48 22)`} /></g>
  {/if}
{/snippet}

{#if step===1}<BeefStewPrep step={2} progress={p}/>
{:else if step===2}
  <BeefStewPrep step={2} progress={1} />{@render season(part(p,.01,.46),false)}{@render season(part(p,.47,.97),true)}
{:else if step===3}
  <g transform="translate(0 -38) scale(1 1.28)">{@render board()}</g>
  {#each halves as xy,i (xy)}
    {@const t=part(p,.012+i*.244,.246+i*.244)}
    <g transform="translate({xy[0]} {xy[1]}) scale(.88)"><Slices progress={t} whole={half} section={crescent} count={6} knife={t>0 && t<1}/></g>
  {/each}
{:else if step===4}
  <g transform="translate(0 -17) scale(1 1.11)">{@render board()}</g>
  {#each stations as xy,i (xy)}
    {@const t=part(p,.01+i*.327,.329+i*.327)}
    <g transform="translate({xy[0]} {xy[1]}) scale({i===1?1.09:1})">{@render chop(i,t,t>0&&t<1)}</g>
  {/each}
{/if}
