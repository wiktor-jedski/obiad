<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Deseed from './ChiliConCarnePrep.svelte';
  import { board, bowl, spoon, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { leaf } from './TarbesSaladFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { dressing,halfMoon } from './ThaiRiceNoodleSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const edges=[-41,-24,-15,-6,3,12,21,41];
  const hearts=[81,237];
  const fragments=sites(16), crystals=sites(22);
  const rip='M-50 -43H0L-3 -32L3 -23L-1 -14L4 -7L0 0L3 6L-2 14L2 25V34H-50Z';
  const other='M0 -43H50V34H2V25L-2 14L3 6L0 0L4 -7L-1 -14L3 -23L-3 -32Z';
  const pepperOutline='M-48 1 Q-54 -6 -47 -10 Q-40 -13 -24 -8 Q-8 -3 6 -1 Q27 3 46 -5 Q39 4 25 7 Q2 13 -19 8 Q-37 3 -48 1Z';
  const pale='M-47 -4 Q-47 -10 -37 -8 Q-19 -3 1 1 Q25 6 40 -2 Q28 7 11 8 Q-10 9 -30 2 Q-43 0 -47 -4Z';
  const vein=(x:number)=> x<=4 ? -7+(x+46)*.20 : 3+(x-4)*.10-(x-4)**2*.006;
  const band=(off:number,reverse=false)=>Array.from({length:22},(_,j)=>{const x=reverse?52-j*5:-53+j*5;return `${x} ${vein(x)+off}`;}).join(' L');
  const boundaries=[-18,-3,.5,4,18];
  const strips=boundaries.slice(0,-1).map((off,j)=>'M'+band(off)+' L'+band(boundaries[j+1],true)+'Z');
</script>

{#snippet onion()}
  {@const down=ease(p,.02,.105)-ease(p,.12,.19)}
  {@const set=ease(p,.105,.27)}
  {@const cuts=12*part(p,.29,.94)}
  {@const k=Math.min(11,Math.floor(cuts))}
  {@const f=cuts-k}
  {@render board()}
  <defs>
    <g id="{id}-bulb"><path d="M-3 -35Q-5 -29 -16 -25Q-34 -18 -33 1Q-32 21 -10 26Q-1 30 9 26Q32 21 33 0Q33 -18 13 -26Q4 -29 3 -35Z" fill="#985276" stroke="#693750"/>
      <path d="M-3 -27Q-28 -7 -12 21M1 -26Q-13 -6 -2 23M4 -25Q25 -7 13 19" stroke="#c185a4" stroke-width="2.3" fill="none"/>
      <path d="m-4 27 -3 4m6 -3 2 4m2 -5 4 3" fill="none" stroke="#7f6148" stroke-width="1.3"/>
    </g>
    {#each [-1,1] as side,h (side)}<clipPath id="{id}-half{h}"><rect x={h===0?-38:0} y="-40" width="38" height="80"/></clipPath>
      <g id="{id}-dome{h}"><g transform="rotate({-side*90})" clip-path="url(#{id}-half{h})"><use href="#{id}-bulb"/></g>
        <path d="M-25 -1Q-20 -24 -2 -29Q16 -27 25 -3Q9 0 -25 -1Z" fill="#e6c6d9" stroke="#995779" stroke-width="1.6"/>
        <path d="M-20 -2Q-15 -20 -2 -24Q11 -20 20 -3M-14 -2Q-9 -16 -2 -18Q8 -13 14 -3M-6 -2Q-2 -15 5 -2" fill="none" stroke="#ae7393" stroke-width="1.4"/>
      </g>
    {/each}
  </defs>
  {#each [-1,1] as side,h (side)}
    {@const cx=160+side*53*set}
    {@const cy=123+9*set}
    {#if set<1}<g transform="translate({cx} {cy}) rotate({-side*90*set})" clip-path="url(#{id}-half{h})" opacity={1-ease(set,.67,1)}><use href="#{id}-bulb"/></g>{/if}
    {#if set>.67}<g transform="translate({cx} {cy})" opacity={ease(set,.67,1)}>
      {#each edges.slice(1) as edge,i (edge)}
        {@const drop=ease(cuts,6*h+Math.min(i,5)+.57,6*h+Math.min(i,5)+.83)}
        {@const mid=(edges[i]+edge)/2}
        <clipPath id="{id}-cut{h}-{i}"><rect x={edges[i]} y="-40" width={edge-edges[i]} height="80"/></clipPath>
        <g transform="translate({(i-5)*4*drop} {((i%2)*5-2)*drop})">
          {#if drop<1}<g clip-path="url(#{id}-cut{h}-{i})" opacity={1-drop}><use href="#{id}-dome{h}"/></g>{/if}
          {#if drop>0}<g transform="translate({mid} -12) rotate(-79) scale({.95+.32*Math.sin((i+1)*Math.PI/8)})" opacity={drop}>{@render halfMoon()}</g>{/if}
        </g>
      {/each}
    </g>{/if}
  {/each}
  {#if p<.27}<g opacity={1-ease(p,.18,.27)}><ChefKnife transform="translate(160 {81+71*down}) rotate(-104) scale(.55) translate(48 22)"/></g>
  {:else if p<.98}
    {@const pos=(n:number)=>107+106*Math.floor(n/6)+edges[1+n%6]}
    {@const chop=part(f,.08,.57)-ease(f,.64,.85)}
    <g opacity={ease(p,.27,.29)-ease(p,.94,.98)}><ChefKnife transform="translate({mix(pos(k),pos(Math.min(11,k+1)),ease(f,.85,1))} {86+47*chop}) rotate(-101) scale(.54) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet lettuce()}
  {@const time=8*part(p,.025,.97)}
  <g transform="translate(160 139) scale(1.09 .87)">{@render bowl()}</g>
  <defs><g id="{id}-leaf">{@render leaf()}</g><clipPath id="{id}-a"><path d={rip}/></clipPath><clipPath id="{id}-b"><path d={other}/></clipPath></defs>
  {#each hearts as cx,h (cx)}
    {#each [3,2,1,0] as depth (depth)}
      {@const f=part(time-(h*4+depth))}
      {@const peel=ease(f,.01,.35)}
      {@const pull=ease(f,.39,.61)}
      {#each [-1,1] as side,s (side)}
        {@const site=fragments[8*h+2*depth+s]}
        {@const fall=ease(f,.57+.045*s,.94+.045*s)}
        {@const angle=(depth-1.5)*16*(1-peel)+side*14*pull*(1-fall)+site.angle*fall}
        {@const x=mix(mix(cx+(depth-1.5)*4,160,peel)+side*14*pull,160+site.x*52+side*5,fall)}
        {@const y=mix(mix(96+3*depth,56,peel),135+10*site.y,fall*fall)}
        <g transform="translate({x} {y}) rotate({angle}) scale({mix(.50,.45,fall)} {mix(.79,.43,fall)})" clip-path="url(#{id}-{s===0?'a':'b'})"><use href="#{id}-leaf"/></g>
      {/each}
    {/each}
  {/each}
  {#if time>0 && time<8}
    {@const active=Math.floor(time)}
    {@const depth=active%4}
    {@const f=time-active}
    {@const peel=ease(f,.01,.35)}
    {@const pull=ease(f,.39,.61)}
    {@const cy=mix(96+3*depth,56,peel)}
    {#each [-1,1] as side (side)}
      {@const grasp=side===1?ease(f,0,.035):ease(f,.29,.39)}
      {@const release=ease(f,.56,.67)}
      {@const x=mix(hearts[Math.floor(active/4)]+(depth-1.5)*4,160,peel)+side*(9+14*pull)}
      <g transform="translate({x} {cy-2-12*(1-grasp+release)}) scale({side*.51} .51)" opacity={grasp*(1-release)}>{@render tongs(1-grasp+release)}</g>
    {/each}
  {/if}
{/snippet}

{#snippet mixing()}
  {@const sauce=2*part(p,.015,.37)}
  {@const sugar=part(p,.37,.57)}
  {@const turn=part(p,.58,.96)}
  {@const stirred=ease(turn,.08,.88)}
  {@const loaded=(ease(sauce,.32,.71)+ease(sauce,1.32,1.71))/2}
  {@render board()}
  <g transform="translate(161 136)">{@render dressing(loaded,stirred)}</g>
  {#if sauce<2}
    {@const f=sauce-Math.floor(sauce)}
    {@const tip=ease(f,.19,.36)-ease(f,.71,.89)}
    {@const x=146}
    <g transform="translate({x+22*(1-ease(f,0,.18))+15*ease(f,.75,1)} {83-7*ease(f,.75,1)}) rotate({-45*tip}) scale(.83)" opacity={1-ease(f,.86,1)}>{@render spoon()}<ellipse rx={11*(1-ease(f,.31,.71))} ry={5*(1-ease(f,.31,.71))} transform="rotate(-20)" fill="#82582e" stroke="none"/></g>
    {@render stream(x-7,86,145,135,'#876239',3.4,ease(f,.31,.38)-ease(f,.67,.73))}
  {/if}
  {#if sugar>0 && sugar<1}<g transform="translate({182+20*ease(sugar,.73,1)} {82-12*ease(sugar,.73,1)}) rotate({-37*ease(sugar,.12,.34)}) scale(.65)" opacity={1-ease(sugar,.76,1)}>{@render spoon()}</g>{/if}
  {#if sugar>0 && stirred<1}
    {#each crystals as s (s.i)}
      {@const fall=part(sugar,.23+.24*s.i/22,.53+.24*s.i/22)}
      <circle cx={mix(179+4*s.x,173+s.x*(6+28*stirred),fall)} cy={mix(80+s.y*2,135+s.y*3,fall*fall)} r={1.6*(1-stirred)} fill={s.i%3?'#a16a38':'#89572d'} stroke="none"/>
    {/each}
  {/if}
  {#if turn>0 && turn<1}
    {@const enter=ease(turn,0,.15)-ease(turn,.85,1)}
    {@const a=part(turn,.13,.86)*4*Math.PI}
    <g transform="translate({161+27*Math.cos(a)} {135+5*Math.sin(a)-27*(1-enter)}) rotate({-12+10*Math.cos(a)}) scale(.78)" opacity={enter}>{@render spoon()}</g>
    <path d="M141 136q8 6 21 3m4 -9q9 -1 16 3" stroke="#efd39a" fill="none" opacity={.75*enter}/>
  {/if}
{/snippet}

{#snippet chilliStrips()}
  {@const t=6*part(p,.53,.965)}
  {@const k=Math.min(5,Math.floor(t))}
  {@const f=t-k}
  {@render board()}
  <g transform="translate(59 114) scale(.33 .85)">{@render plate()}</g>
  <g transform="translate(163 116) scale(1.42 1.26)">
    <path transform="translate(-31 -4)" d="M-44 -9q-10 -1 -15 -10l-3 2q3 10 15 13l6 1Z" fill="#708a49" stroke="#556836" stroke-width="1.1"/>
    {#each [0,1] as h (h)}
      {#each [0,1,2,3,4,5,6,7] as i (i)}
        <ellipse cx={-76+(i%4)*2+h*3} cy={-4+Math.floor(i/4)*3+h*4} rx="2.1" ry="1.45" fill="#fbe3a5" stroke="#bc8d54" stroke-width=".6"/>
      {/each}
    {/each}
  </g>
  <defs><g id="{id}-pep"><path d={pepperOutline} fill="#d65136" stroke="#943e31" stroke-width="1.6"/><path d={pale} fill="#ef996d" stroke="#d76c4c" stroke-width="1"/></g></defs>
  <g transform="translate(163 116) scale(1.42 1.26)">
    {#each [-1,1] as side,h (side)}
      {@const cy=side*14.4}
      {#each strips as path,j (path)}
        {@const cut=h===0?j:3-j}
        {@const release=ease(t,h*3+Math.min(2,cut)+.72,h*3+Math.min(2,cut)+.98)}
        <clipPath id="{id}-strip{h}-{j}"><path d={path}/></clipPath>
        <g transform="translate({(j-1.5)*2*release} {cy+(h===0?(j-3)*1.45:j*3)*release})" clip-path="url(#{id}-strip{h}-{j})"><use href="#{id}-pep"/></g>
      {/each}
    {/each}
    {#if t<6}
      {@const sweep=part(f,.08,.72)}
      {@const retreat=ease(f,.77,1)}
      {@const x=-52+100*(sweep-retreat)}
      {@const y0=(k<3?-14.4:14.4)+boundaries[k<3?1+k%3:3-k%3]}
      {@const next=Math.min(5,k+1)}
      {@const y1=(next<3?-14.4:14.4)+boundaries[next<3?1+next%3:3-next%3]}
      <ChefKnife transform="translate({x} {mix(y0,y1,retreat)+vein(x)-16*Math.sin(retreat*Math.PI)}) scale(-.40 .40) translate(48 22)"/>
    {/if}
  </g>
{/snippet}

{#if step===6}{@render mixing()}
{:else if step===7}{@render onion()}
{:else if step===8}{@render lettuce()}
{:else if step===22}
  <g display={p<.53 ? undefined : 'none'}><Deseed step={4} progress={.653*part(p,0,.53)}/></g>
  {#if p>=.53}{@render chilliStrips()}{/if}
{/if}
