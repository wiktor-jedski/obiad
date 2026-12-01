<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { sprig, chopped } from './ChickenCouscousFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { peeledOnion } from './OnionPrep.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { crescent } from './BakedWhiteSausageWithOnionAndApplesFood.svelte';
  import { carrot, coin } from './BeefStewFood.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { rosemary } from './BakedGiltheadBreamFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const halves=[0,1], sides=[-1,1];
  const bulbEdges=[-2,10,24,38,51,63,76];
  const rootEdges=Array.from({length:15},(_,i)=>-2+i*144/14);
  const cloves=Array.from({length:10},(_,i)=>({x:67+(i%5)*46+(i>4?8:0),y:101+41*Math.floor(i/5),a:(i*17)%30-15}));
  const roots=[-27,-17,-7,3,13,22];
  const herbEdges=[-35,-18,-8,2,12,22,35];
  const parsleySprigs=[[-4,-5,-26],[4,2,9],[-1,9,24]];
  const flakes=[0,1,2,3,4,5];
  const needles=Array.from({length:24},(_,i)=>({x:-16+(i%4)*12,y:-14+Math.floor(i/4)*5.5,a:((i*17)%27)-13}));
</script>

{#snippet vegetables()}
  {@const split=ease(p,.089,.165)}
  {@const face=ease(p,.115,.171)}
  {@const onion=10*part(p,.174,.555)}
  {@const root=13*part(p,.57,.956)}
  {@render board()}
  {#each halves as h (h)}
    {@const left=76+111*h}
    {@const completed=Math.min(5,Math.max(0,Math.floor(onion-h*5+.46)))}
    {#if face<1}
      <clipPath id="{id}-bulb{h}"><rect x={h?148:95} y="65" width="53" height="88"/></clipPath>
      <g transform="translate({mix(151,left+27,split)} {mix(103,97,split)}) rotate({(h?-84:84)*split}) scale(.72) translate(-148 -115)" opacity={1-face}>
        <g clip-path="url(#{id}-bulb{h})">{@render peeledOnion()}</g>
      </g>
    {/if}
    <g transform="translate({left} 113) scale(.80 .63)" opacity={face}>
      {#each bulbEdges.slice(1) as right,i (right)}
        {@const a=bulbEdges[i]}
        {@const mid=(a+right)/2}
        {@const release=i<completed || completed===5 ? ease(onion,5*h+Math.min(i,4)+.54,5*h+Math.min(i,4)+.93):0}
        <clipPath id="{id}-slice{h}-{i}"><rect x={a} y="-55" width={right-a} height="68"/></clipPath>
        <g transform="translate({(i-3)*6.8*release} {(i%2===0?-8:5)*release})">
          {#if release<1}<g clip-path="url(#{id}-slice{h}-{i})" opacity={1-release}>{@render onionHalf()}</g>{/if}
          {#if release>0}<g transform="translate({mid} -11) scale({.98+.59*Math.sin((i+.5)*Math.PI/6)} {1.8+.3*Math.sin((i+.5)*Math.PI/6)})" opacity={release}>{@render crescent()}</g>{/if}
        </g>
      {/each}
    </g>
  {/each}
  <g transform="translate(111 145)">
    {#each rootEdges.slice(1) as right,i (right)}
      {@const a=rootEdges[i]}
      {@const center=(a+right)/2}
      {@const release=ease(root,Math.min(12,i)+.52,Math.min(12,i)+.92)}
      {@const radius=.27+.70*Math.min(1,center/105)}
      <clipPath id="{id}-coin{i}"><rect x={a} y="-17" width={right-a} height="34"/></clipPath>
      <g transform="translate({(i-11)*4.45*release} {(i%2?7:-7)*release})">
        {#if release<1}<g clip-path="url(#{id}-coin{i})" opacity={1-release}>{@render carrot()}</g>{/if}
        {#if release>0}<g transform="translate({center} 0) rotate({(i%3-1)*11}) scale({radius*.80} {radius})" opacity={release}>{@render coin()}</g>{/if}
      </g>
    {/each}
  </g>
  {#if p<.172}
    {@const down=ease(p,.017,.089)-ease(p,.103,.155)}
    <g opacity={1-ease(p,.145,.172)}><ChefKnife transform="translate(151 {78+49*down}) rotate(-89) scale(.54) translate(48 22)"/></g>
  {:else if p<.557}
    {@const k=Math.min(9,Math.floor(onion))}
    {@const f=onion-k}
    {@const site=(i:number)=>76+111*Math.floor(i/5)+.80*bulbEdges[1+i%5]}
    <ChefKnife transform="translate({mix(site(k),site(Math.min(9,k+1)),ease(f,.81,1))} {74+39*(ease(f,.04,.54)-ease(f,.59,.81))}) rotate(-89) scale(.53) translate(48 22)"/>
  {:else if p<.99}
    {@const k=Math.min(12,Math.floor(root))}
    {@const f=root-k}
    <g opacity={ease(p,.557,.57)-ease(p,.957,.99)}><ChefKnife transform="translate({111+mix(rootEdges[k+1],rootEdges[Math.min(13,k+2)],ease(f,.81,1))} {126+34*(ease(f,.05,.52)-ease(f,.60,.81))}) rotate(-92) scale(.54) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet garlic()}
  {@const time=10*part(p,.02,.94)}
  {@render board()}
  {#each cloves as c,i (c)}
    {@const peel=ease(time-i,.13,.81)}
    <g transform="translate({c.x} {c.y}) rotate({c.a}) scale(.63)">
      {@render whole('garlic')}
      {#each sides as side (side)}
        <g transform="translate({side*(12+6*(i%2))*peel} {-35*peel}) rotate({side*45*peel})" opacity={1-ease(time-i,.67,.95)}>
          <path d={side<0?'M-6 -30Q-5 -23 -17 -16Q-32 -2 -17 13Q-9 19 -5 14Q-15 0 -7 -12Z':'M-6 -30Q8 -29 18 -13Q26 2 17 10Q7 18 -5 15Q-15 0 -7 -12Z'} fill={side<0?'#c29783':'#dec1ac'} stroke="#9b7868" stroke-width="1.7"/>
          <path d={side<0?'M-10 -15Q-22 -1 -14 10':'M-2 -23Q16 -8 12 6'} stroke="#f2d9c3" fill="none"/>
        </g>
      {/each}
    </g>
  {/each}
  {#if p<.98}
    {@const k=Math.min(9,Math.floor(time))}
    {@const f=time-k}
    {@const lift=ease(f,.13,.81)}
    {@const shift=ease(f,.81,1)}
    {@const n=cloves[Math.min(9,k+1)]}
    <g opacity={1-ease(p,.94,.98)}><ChefKnife transform="translate({mix(cloves[k].x-7+10*lift,n.x-7,shift)} {mix(cloves[k].y-4-25*lift,n.y-4,shift)-10*Math.sin(Math.PI*shift)}) rotate(-35) scale(.49) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet needle()}
  <path d="M-8 1Q-1 -3 8 -1Q3 2 -8 1Z" fill="#77996b" stroke="#4b704e" stroke-width=".9"/>
{/snippet}
{#snippet cutHerbs(x:number,t:number,parsley:boolean)}
  {@const kind=parsley?'parsley':'rosemary'}
  {@const done=Math.min(5,Math.floor(t+.46))}
  <g transform="translate({x} 122)">
    <defs>
      <g id="{id}-{kind}">
        {#if parsley}
          {#each parsleySprigs as s (s)}<g transform="translate({s[0]} {s[1]}) rotate({s[2]}) scale(.83)">{@render sprig()}</g>{/each}
        {:else}
          {#each needles as n (n)}<g transform="translate({n.x} {n.y}) rotate({n.a})">{@render needle()}</g>{/each}
        {/if}
      </g>
    </defs>
    {#if done<5}
      <clipPath id="{id}-{kind}-rest"><rect x={herbEdges[done]} y="-32" width={36-herbEdges[done]} height="64"/></clipPath>
      <g clip-path="url(#{id}-{kind}-rest)"><use href="#{id}-{kind}"/></g>
    {/if}
    {#each herbEdges.slice(1) as right,i (right)}
      {#if i<done || done===5}
        {@const a=herbEdges[i]}
        {@const release=ease(t,Math.min(i,4)+.54,Math.min(i,4)+.92)}
        {#if release<1}
          <clipPath id="{id}-{kind}-cut{i}"><rect x={a} y="-32" width={right-a} height="64"/></clipPath>
          <g clip-path="url(#{id}-{kind}-cut{i})" opacity={1-release}><use href="#{id}-{kind}"/></g>
        {/if}
        <g opacity={release}>
          {#each flakes as j (j)}
            {@const seed=i*7+j}
            {@const fy=((j*11+i*3)%23)-11}
            <g transform="translate({a+(right-a)*(.23+.52*((j*7+i)%9)/8)+(i-3)*release} {fy*(1+.29*release)+(i%2?2:-2)}) rotate({seed*41})">
              {#if parsley}<g transform="scale(.67)">{@render chopped()}</g>
              {:else}<path d="M-2.8 .8Q-1.6 -1.6 3.2 -.8Q1 1.8 -2.8 .8Z" fill="#709065" stroke="#486744" stroke-width=".8"/>{/if}
            </g>
          {/each}
        </g>
      {/if}
    {/each}
    {#if t>0 && t<5}
      {@const k=Math.floor(t)}
      {@const f=t-k}
      <g opacity={ease(t,0,.12)-ease(t,4.84,5)}><ChefKnife transform="translate({mix(herbEdges[k+1],herbEdges[Math.min(5,k+2)],ease(f,.81,1))} {-33+52*(ease(f,.04,.54)-ease(f,.60,.81))}) rotate(-90) scale(.58) translate(48 22)"/></g>
    {/if}
  </g>
{/snippet}

{#snippet herbs()}
  {@const strip=2*part(p,.022,.28)}
  {@const chop=5*part(p,.295,.58)}
  {@render board()}
  {#each halves as h (h)}
    {@const f=strip-h}
    {@const edge=mix(-39,40,ease(f,.08,.82))}
    <g transform="translate(102 {102+h*36}) scale(1.13)">
      <path d="M-36 4Q-4 .5 32 -3" stroke="#8e8058" fill="none" stroke-width="2.3"/>
      <clipPath id="{id}-stem{h}"><rect x={edge} y="-22" width="84" height="44"/></clipPath>
      {#if f<.82}<g clip-path="url(#{id}-stem{h})">{@render rosemary()}</g>{/if}
    </g>
    {#each roots as x,j (x)}
      {#each halves as k (k)}
        {@const free=ease(edge,x,x+14)}
        {@const n=needles[12*h+2*j+k]}
        {#if free>0 && chop===0}<g transform="translate({mix(102+1.13*(x+6),165+n.x,free)} {mix(102+h*36+(k?4:-6),122+n.y,free)-9*Math.sin(free*Math.PI)}) rotate({mix(k?25:-41,n.a,free)})" opacity={Math.min(1,4*free)}>{@render needle()}</g>{/if}
      {/each}
    {/each}
    {#if f>0 && f<1}<g transform="translate({102+1.13*edge} {102+h*36}) rotate(-12) scale(.62)" opacity={ease(f,0,.08)-ease(f,.83,1)}>{@render fork()}</g>{/if}
  {/each}
  {#if chop>0}{@render cutHerbs(165,chop,false)}{/if}
  {@render cutHerbs(238,5*part(p,.605,.976),true)}
{/snippet}

{#if step===2}{@render vegetables()}
{:else if step===3}{@render garlic()}
{:else if step===4}{@render herbs()}{/if}
