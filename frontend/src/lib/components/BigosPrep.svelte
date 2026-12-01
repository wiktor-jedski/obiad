<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import CarbonaraCut from './CarbonaraCut.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { leaf } from './CabbageRollFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { cap, prune, vessel } from './BigosFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const slices=[-24,-16,-8,0,8,16,24];
  const cabbageBands=Array.from({length:13},(_,i)=>-60+i*10);
  const brineBands=Array.from({length:11},(_,i)=>-65+i*13);
  const ribbons=Array.from({length:6},(_,r)=>`M-62 ${r*7-18} `+Array.from({length:10},(_,i)=>`q3 ${Math.sin(r+i*1.5)*3} 6.1 ${Math.sin(r+i)*2} t6.1 .4`).join(' '));
  const sausageOutline='M-63 -10 Q-58 -19 -45 -16 Q-9 -3 23 -11 Q48 -21 60 -16 Q70 -9 63 4 Q58 12 36 15 Q-10 27 -52 10 Q-68 5 -63 -10Z';
  const linkEdges=[-67,-44,-22,0,22,44,68];
</script>

{#snippet strips(fruit:boolean)}
  {@const t=part(p,.035,.94)*10}
  {@const n=Math.min(9,Math.floor(t))}
  {@const f=t-n}
  {@const down=ease(f,.04,.55)-ease(f,.63,.87)}
  {@const shift=ease(f,.84,1)}
  {@const centers=[105,219]}
  {@const size=1.48}
  {@render board()}
  <defs><g id="{id}-whole">{#if fruit}{@render prune()}{:else}{@render cap()}{/if}</g></defs>
  {#each centers as cx,h (cx)}
    {@const count=Math.max(0,Math.min(5,n+Number(f>=.55)-h*5))}
    <g transform="translate({cx} {119+6*h}) scale({size})">
      {#if count<5}<clipPath id="{id}-uncut{h}"><rect x={slices[count]} y="-25" width={25-slices[count]} height="50" /></clipPath><use href="#{id}-whole" clip-path="url(#{id}-uncut{h})" />{/if}
      {#each slices.slice(1) as right,i (right)}
        {#if i<count || count===5}
          {@const release=ease(t,h*5+Math.min(i,4)+.55,h*5+Math.min(i,4)+.96)}
          <clipPath id="{id}-cut{h}-{i}"><rect x={slices[i]} y="-25" width={right-slices[i]} height="50" /></clipPath>
          <g transform="translate({(i===5?4:(i-5)*3.2)*release} {((i%3)-1)*6*release}) rotate({(-22+4*i)*release} {right-4} 0)">
            <use href="#{id}-whole" clip-path="url(#{id}-cut{h}-{i})" />
            {#if i<5}
              {@const heights=fruit?[-12,-17,-18,-17,-13]:[-13,-18,-21,-17,-12]}
              {@const feet=fruit?[9,15,17,14,9]:[-3,14,20,17,-3]}
              <path d="M{right-.4} {heights[i]} q{2.8*release} 1 {2.8*release} 4 l0 {feet[i]-heights[i]-5} l{-2.8*release} 2Z" fill={fruit?'#a56d75':'#e0bd93'} stroke="none" opacity={release} />
            {/if}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {@const bx=(k:number)=>centers[Math.floor(k/5)]+size*slices[k%5+1]}
  {@const cy=(k:number)=>119+6*Math.floor(k/5)}
  <g opacity={1-ease(p,.94,.998)}><ChefKnife transform="translate({mix(bx(n),bx(Math.min(9,n+1)),shift)} {mix(cy(n),cy(Math.min(9,n+1)),shift)-43+77*down}) rotate({-36-68*down}) scale(.78) translate(48 22)" /></g>
{/snippet}

{#snippet chopAndTip()}
  {@const t=part(p,.015,.47)*9}
  {@const n=Math.min(8,Math.floor(t))}
  {@const f=t-n}
  {@const done=n+Number(f>=.54)}
  {@const down=ease(f,.05,.54)-ease(f,.62,.86)}
  {@const lift=ease(p,.48,.61)}
  {@const turn=ease(p,.59,.70)*.48}
  {@const depart=ease(p,.91,.995)}
  {@const cx=mix(160,93,lift)-236*depart}
  {@const cy=mix(115,63,lift)-45*depart}
  {@const size=1-.36*lift}
  {@const potX=207+257*(1-lift)-47*depart}
  <g transform="translate({potX} 123)">{@render vessel()}</g>
  <g transform="translate({cx} {cy}) rotate({turn*180/Math.PI}) scale({size}) translate(-160 -115)">{@render board()}</g>
  <defs><g id="{id}-strands" fill="none">{#each ribbons as d,r (r)}<path {d} stroke="#9f8c5c" stroke-width="4.7" /><path {d} stroke={['#f5e6ae','#e8d699','#f2e7c1'][r%3]} stroke-width="3.2" />{/each}</g></defs>
  {#if done<9}
    <clipPath id="{id}-left"><rect x={brineBands[done]} y="-34" width="145" height="70" /></clipPath>
    <use href="#{id}-strands" transform="translate(160 115)" clip-path="url(#{id}-left)" />
  {/if}
  {#each brineBands.slice(1) as edge,i (edge)}
    {#if i<done || done===9}
      {@const spread=ease(t,Math.min(i,8)+.54,Math.min(i,8)+.93)}
      {@const offset=(i===9?4:(i-9)*3.3)*spread}
      <clipPath id="{id}-band{i}"><rect x={brineBands[i]} y="-36" width="13" height="72" /></clipPath>
      {#each ribbons as d,r (r)}
        {@const at=.685+(9-i)*.012+r*.006}
        {@const slide=ease(p,at-.075,at)}
        {@const fall=part(p,at,at+.095)}
        {@const mx=(brineBands[i]+6.5)}
        {@const my=r*7-18}
        {@const x=mix(mx+offset,116,slide)*size}
        {@const y=mix(my,1,slide)*size}
        {@const a=i*2.39+r*.83}
        {@const radius=Math.sqrt((i+.5)/10)}
        <g transform="translate({mix(cx+x*Math.cos(turn)-y*Math.sin(turn),potX+radius*49*Math.cos(a),fall)} {mix(cy+x*Math.sin(turn)+y*Math.cos(turn),123+radius*9*Math.sin(a)-3,fall*fall)}) rotate({turn*57*(1-fall)+34*Math.sin(a)*fall}) scale({size+.15*fall}) translate({-mx} {-my})">
          <g clip-path="url(#{id}-band{i})" fill="none"><path {d} stroke="#9f8c5c" stroke-width="4.7" /><path {d} stroke={['#f5e6ae','#e8d699','#f2e7c1'][r%3]} stroke-width="3.2" /></g>
        </g>
      {/each}
    {/if}
  {/each}
  {#if p<.50}<g opacity={1-ease(p,.46,.50)}><ChefKnife transform="translate({160+mix(brineBands[n+1],brineBands[Math.min(9,n+2)],ease(f,.84,1))} {77+60*down}) rotate({-40-64*down}) scale(.72) translate(48 22)" /></g>{/if}
{/snippet}

{#snippet whiteHead()}
  <path d="M-58 6 Q-62 -15 -45 -29 Q-38 -42 -20 -42 Q-5 -54 12 -46 Q36 -49 48 -32 Q61 -24 59 -6 Q67 9 50 25 Q39 42 17 42 Q-4 49 -20 40 Q-43 39 -51 22Z" fill="#d3dc99" stroke="#849567" />
  <path d="M-52 -5 Q-59 -25 -37 -32 Q-35 -19 -20 -16 Q-7 -14 0 0 Q-17 -6 -37 1 Q-48 12 -52 -5Z M5 1 Q12 -24 31 -32 Q41 -38 49 -31 Q47 -16 59 -9 Q51 8 26 10Z M-51 8 Q-31 -5 -13 7 Q0 16 11 8 Q4 27 19 39 Q1 47 -21 37 Q-43 38 -51 8Z" fill="#b7ca87" stroke="#91a76e" stroke-width="1.6" />
  <path d="M-45 5 Q-27 4 -14 16 T14 37 M-20 12 q-3 10 5 16 M-34 -25 q12 5 19 17 M11 7 Q20 -7 45 -22 M29 -9 q4 2 14 0 M-12 -37 q14 -8 26 -2 m-18 7 q10 -5 19 -1" stroke="#f1edc3" stroke-width="2.3" fill="none" />
{/snippet}
{#snippet shredCabbage()}
  {@const t=part(p,.31,.96)*11}
  {@const n=Math.min(10,Math.floor(t))}
  {@const f=t-n}
  {@const done=n+Number(f>=.54)}
  {@const down=ease(f,.035,.54)-ease(f,.59,.84)}
  {@render board()}
  <defs><g id="{id}-head">{@render whiteHead()}</g></defs>
  <g transform="translate(167 117) scale(.98 .90)">
    {#if done<11}<clipPath id="{id}-headRest"><rect x={done?cabbageBands[done]:-65} y="-58" width="129" height="111" /></clipPath><use href="#{id}-head" clip-path="url(#{id}-headRest)" />{/if}
    {#each cabbageBands.slice(1) as right,i (right)}
      {#if i<done || done===11}
        {@const r=ease(t,Math.min(i,10)+.54,Math.min(i,10)+.99)}
        {@const cx=right-5}
        {@const x=cx+(i===11?7:(i-11)*4.65)*r}
        <clipPath id="{id}-shred{i}"><rect x={i===0?-65:cabbageBands[i]} y="-58" width={i===0||i===11?15:10} height="110" /></clipPath>
        {#if r<1}<g transform="translate({x-cx} 0)" opacity={1-r}><use href="#{id}-head" clip-path="url(#{id}-shred{i})" /></g>{/if}
        {#each [-1,0,1] as h (h)}
          {@const length=(26+2*h)*Math.sqrt(1-(cx/65)**2)}
          <g opacity={r} transform="translate({x+h*3.1} {h*5+(i%3-1)*4*r}) rotate({-88+(25*Math.sin(i*1.6)+h*9)*r})">
            <path d="M{-length} 1 q{length*.28} -5 {length*.58} -2 t{length*.7} -1 q{length*.4} -4 {length*.69} 0 q{-length*.35} -1 {-length*.67} 3 t{-length*.73} 1 q{-length*.30} -1 {-length*.57} 1Z" fill={h===0?'#d7e49e':'#c6da8e'} stroke="#849460" stroke-width="1.25" />
          </g>
        {/each}
      {/if}
    {/each}
  </g>
  {#each [-1,1] as side,h (side)}
    {@const peel=ease(p,.025+h*.11,.17+h*.11)}
    {@const exit=ease(peel,.48,1)}
    {@const x=167+side*(30+156*peel)}
    {@const y=117-33*Math.sin(Math.PI*peel)-34*exit}
    {#if peel<1}
      <g transform="translate({x} {y}) rotate({side*(19+41*peel)}) scale(.45 .58)" opacity={1-ease(peel,.90,1)}>{@render leaf(0)}</g>
      {#if p>=h*.11 && p<.18+h*.11}<g transform="translate({x} {y-5-26*(1-ease(p,h*.11,.023+h*.11))}) scale(.58)">{@render tongs(1-ease(p,h*.11,.026+h*.11))}</g>{/if}
    {/if}
  {/each}
  {#if p>=.285}<g opacity={ease(p,.285,.315)-ease(p,.96,1)}><ChefKnife transform="translate({167+.98*mix(cabbageBands[n+1],cabbageBands[Math.min(11,n+2)],ease(f,.84,1))} {72+87*down}) rotate({-31-73*down}) scale(.82) translate(48 22)" /></g>{/if}
{/snippet}

{#snippet peeledLink()}
  <path d={sausageOutline} fill="#bc775b" stroke="#7f4b39" />
  <ellipse cx="-58" cy="-2" rx="8" ry="13" fill="#d6967b" stroke="#9c5e47" stroke-width="1.5" />
  <path d="m-60 -9 3 2 m-5 5 2 -1 m4 5 2 -2 m17 1 4 2 m8 -5 3 1 m20 5 3 -.1 m17 -9 4 -.6 m12 6 3 -2 m14 -9 4 -1 m-88 5 5 2" stroke="#edd1ae" stroke-width="2" fill="none" />
{/snippet}
{#snippet uncasing()}
  {@const score=ease(p,.045,.30)}
  {@const peel=ease(p,.36,.83)}
  {@const toss=ease(p,.84,.98)}
  {@const x=-64+130*peel}
  {@render board()}
  <g transform="translate(154 125) scale(1.18)">
    {@render peeledLink()}
    <defs><clipPath id="{id}-intact"><rect x={x} y="-27" width="137" height="52" /></clipPath></defs>
    {#if peel<1}<g clip-path="url(#{id}-intact)"><path d={sausageOutline} fill="#a25a40" stroke="#764330" /><path d="M-52 -11 Q-19 1 1 -2 M15 -4 q18 -2 29 -6 M-37 7 q18 7 28 5" fill="none" stroke="#ce8864" stroke-width="2.4" /><path d="M-60 -6 Q-8 12 61 -8" pathLength="1" stroke-dasharray="{score} 2" fill="none" stroke="#e9b18b" stroke-width="1.35" /></g>{/if}
    {#if peel>0}<g transform="translate({88*toss} {-91*toss})" opacity={1-ease(toss,.66,1)}>
      <path d="M{x} {-4+7*Math.sin(Math.PI*peel)} Q{x-6} {-8-13*peel} {x-16*peel} {-12-21*peel} Q{x-19*peel} {-20-24*peel} {x-28*peel} {-26-27*peel} l{-7*peel} {6*peel} Q{x-24*peel} {-14-25*peel} {x-30*peel} {-15-11*peel} Q{x-6} {-8-7*peel} {x} {7+4*Math.sin(Math.PI*peel)}Z" fill="#d5a180" fill-opacity=".87" stroke="#98674f" stroke-width="1.4" />
      <path d="M{x-3} -2 q{-8*peel} {-7*peel} {-10*peel} {-17*peel} t{-15*peel} {-23*peel}" fill="none" stroke="#edd1aa" stroke-width="1.2" />
    </g>{/if}
  </g>
  {#if p<.36}<g opacity={1-ease(p,.30,.36)}><ChefKnife transform="translate({154+1.18*(-60+121*score)} {125+1.18*(-7+8*Math.sin(Math.PI*score))-17*(1-ease(p,0,.045))}) rotate(-13) scale(.67) translate(48 22)" /></g>
  {:else if p<.99}<g transform="translate({154+1.18*(x-32*peel+88*toss)} {125+1.18*(-4-46*peel-91*toss)}) scale(.55)">{@render tongs(1-ease(p,.36,.4))}</g>{/if}
{/snippet}

{#snippet diceLink(t:number)}
  {@const cuts=part(t,.02,.94)*6}
  {@const n=Math.min(5,Math.floor(cuts))}
  {@const f=cuts-n}
  {@const done=n+Number(f>=.56)}
  {@const cross=Math.max(0,done-1)}
  {@const split=ease(cuts,.56,.94)}
  {@const down=ease(f,.04,.56)-ease(f,.63,.88)}
  {@const next=ease(f,.85,1)}
  {@render board()}
  <defs><g id="{id}-link">{@render peeledLink()}</g></defs>
  <g transform="translate(158 117) scale(1.16)">
    {#each [-1,1] as side (side)}
      <clipPath id="{id}-half{side}"><rect x="-68" y={side<0?-26:0} width="137" height="26" /></clipPath>
      <defs><g id="{id}-row{side}" clip-path="url(#{id}-half{side})"><use href="#{id}-link" /></g></defs>
      <g transform="translate(0 {side*5*split})">
        {#each linkEdges.slice(1) as right,i (right)}
          {#if i<=cross || cross===5}
            {@const release=ease(cuts,1+Math.min(i,4)+.56,1+Math.min(i,4)+.94)}
            <clipPath id="{id}-slice{side}-{i}"><rect x={linkEdges[i]} y="-26" width={(i===cross && cross<5?68:right)-linkEdges[i]} height="52" /></clipPath>
            <g transform="translate({(i-4.5)*3.6*release} {side*(i%2)*release})" clip-path="url(#{id}-slice{side}-{i})"><use href="#{id}-row{side}" /></g>
          {/if}
        {/each}
      </g>
    {/each}
  </g>
  {@const x=n===0?mix(183,85,ease(f,.05,.56))+22*next:158+1.16*mix(linkEdges[n],linkEdges[Math.min(5,n+1)],next)}
  <g opacity={1-ease(t,.94,1)}><ChefKnife transform="translate({x} {n===0?108+10*down:87+59*down}) rotate({n===0?-8-30*next:-38-66*down}) scale(.77) translate(48 22)" /></g>
{/snippet}

{#snippet diceIngredients()}
  {@const onionAway=ease(p,.24,.33)}
  {@const baconIn=ease(p,.25,.34)}
  {@const baconAway=ease(p,.57,.67)}
  {@const linkIn=ease(p,.58,.68)}
  <g transform="translate({-5*onionAway} {12*onionAway}) scale({1-.49*onionAway})"><OnionPrep action="dice" progress={part(p,0,.24)} /></g>
  {#if baconIn>0}
    <g transform="translate({mix(12,163,baconAway)} {16+199*(1-baconIn)-4*baconAway}) scale({.92-.41*baconAway})"><CarbonaraCut progress={part(p,.32,.57)} /></g>
  {/if}
  {#if linkIn>0}<g transform="translate(31 {44+150*(1-linkIn)}) scale(.82)">{@render diceLink(part(p,.66,1))}</g>{/if}
{/snippet}

{#if step===4 || step===18}{@render strips(step===18)}
{:else if step===6}{@render chopAndTip()}
{:else if step===8}{@render shredCabbage()}
{:else if step===15}{@render diceIngredients()}
{:else if step===14}{@render uncasing()}{/if}
