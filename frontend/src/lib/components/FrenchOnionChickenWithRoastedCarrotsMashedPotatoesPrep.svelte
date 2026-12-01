<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { onionHalf } from './MejadraOnion.svelte';
  import { onion } from './FrenchOnionSoupFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { towel, shower } from './RatatouilleFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { potato } from './PierogiFood.svelte';
  import { root, bulb, carrotSlice, cube } from './FrenchOnionChickenWithRoastedCarrotsMashedPotatoesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const veg=[[70,114,208,99],[125,119,252,117],[96,136,208,143]];
  const sides=[-1,1], bands=[-25,-8,8,25], cols=[-36,-23,-10,3,16,27,37];
  const slices=[12,31,45,59,73,87,101,115,130];
  const onionPieces=[0,1,2,3,4,5,6,7];
  const arc=(t:number)=>Math.sin(Math.PI*t);
</script>

{#snippet knife(x:number,y:number,angle:number,size:number)}<ChefKnife transform="translate({x} {y}) rotate({angle}) scale({size}) translate(48 22)"/>{/snippet}
{#snippet wash()}
  {@const time=3*part(p,.035,.68)}
  {@const dry=3*part(p,.69,.97)}
  {@const stream=ease(p,.02,.08)-ease(p,.61,.68)}
  <g transform="translate(0 13) scale(.61 .93)">{@render basin()}</g>
  <g transform="translate(94 133) scale(.76)">{@render colander()}</g>
  <g transform="translate(126 24) scale(.63 .86)">{@render board()}</g>
  {#each veg as v,i (v)}
    {@const f=part(time-i)}
    {@const rinse=ease(f,.01,.30)}
    {@const carry=ease(f,.51,.94)}
    {@const x=mix(mix(v[0],95,rinse),v[2],carry)}
    {@const y=mix(mix(v[1],110,rinse),v[3],carry)-23*arc(carry)}
    {@const wet=rinse*(1-ease(dry-i,.30,.51))}
    <g transform="translate({x} {y}) rotate({8*arc(rinse)+10*Math.sin(2*Math.PI*part(f,.3,.51))})">
      {#if i===0}<g transform="rotate(-10) scale(.54 .66) translate(-70 0)">{@render root(1)}</g>
      {:else if i===1}<g transform="scale(.60)">{@render potato(true)}</g>
      {:else}<g transform="scale(.51)">{@render bulb()}</g>{/if}
      <g fill="#d5eeee" stroke="#80a6ae" stroke-width=".7" opacity={wet}><path d="M-9 -6q-5 5 -1 6q4 -.2 1 -6Z M5 1q-3 5 .4 5q3 -.5 -.4 -5Z"/></g>
    </g>
  {/each}
  {@render shower(98,43,61,stream)}
  {#if dry>0 && p<.99}
    {@const k=Math.min(2,Math.floor(dry))}
    {@const f=dry-k}
    {@const glide=ease(f,.7,1)}
    {@const down=ease(f,.04,.32)-ease(f,.55,.79)}
    <g transform="translate({mix(veg[k][2],veg[Math.min(2,k+1)][2],glide)} {mix(veg[k][3],veg[Math.min(2,k+1)][3],glide)-32+28*down}) scale(.72 .83)" opacity={ease(p,.69,.72)-ease(p,.966,.99)}>{@render towel((k+down)/3)}</g>
  {/if}
{/snippet}

{#snippet carrotPrep()}
  {@const trim=2*part(p,.025,.22)}
  {@const peel=3*part(p,.24,.53)}
  {@const time=7*part(p,.56,.95)}
  {@render board()}
  <g transform="translate(81 120) scale(1.19)">
    <defs><g id="{id}-skin">{@render root(1)}</g></defs>
    {#each [0,1] as end (end)}
      {@const apart=ease(trim-end,.63,.94)}
      <clipPath id="{id}-trim{end}"><rect x={end?130:-4} y="-22" width={end?19:16} height="44"/></clipPath>
      <g transform="translate({(end?13:-13)*apart} {11*apart}) rotate({(end?13:-22)*apart} {end?130:12} 0)" opacity={1-ease(p,.22,.28)}><use href="#{id}-skin" clip-path="url(#{id}-trim{end})"/></g>
    {/each}
    <clipPath id="{id}-trimmed"><rect x="12" y="-18" width="118" height="36"/></clipPath>
    <mask id="{id}-peel" maskUnits="userSpaceOnUse" x="10" y="-18" width="124" height="37"><rect x="10" y="-18" width="124" height="37" fill="white" stroke="none"/>
      {#each [0,1,2] as r (r)}<rect x="11" y={-18+12*r} width={120*ease(peel-r,.09,.75)} height="12.3" fill="black" stroke="none"/>{/each}
    </mask>
    <defs><g id="{id}-vegetable" clip-path="url(#{id}-trimmed)">{@render root(0)}<use href="#{id}-skin" mask="url(#{id}-peel)"/></g></defs>
    {#each slices.slice(1) as right,c (right)}
      {@const left=slices[c]}
      {@const at=Math.min(c,6)+.68}
      {@const released=ease(time,at,at+.27)}
      {@const a=c===0?-8:left}
      {@const b=c===7?152:right}
      {@const mid=(left+right)/2}
      {@const size=.42+.55*mid/130}
      <clipPath id="{id}-wedge{c}"><path d="M{a+11} -22 H{b+11} L{b-11} 22 H{a-11}Z"/></clipPath>
      <g transform="translate({(c-4)*6*released} {((c%2)*2-1)*3*released})">
        {#if released<1}<use href="#{id}-vegetable" clip-path="url(#{id}-wedge{c})" opacity={1-released}/>{/if}
        {#if released>0}<g transform="translate({mid} 0) rotate({-62+6*released}) scale({size})" opacity={released}>{@render carrotSlice()}</g>{/if}
      </g>
    {/each}
    {#each [0,1,2] as r (r)}
      {@const pass=ease(peel-r,.09,.75)}
      {@const fall=ease(peel-r,.69,.96)}
      {#if pass>0 && p<.57}<g transform="translate({mix(13+115*pass,110+5*r,fall)} {mix((r-1)*(2+6*pass),23+5*r,fall)})" opacity={1-ease(p,.52,.57)}><path d="M0 0 q-6 7 -13 3 t-17 3" fill="none" stroke="#bc763d" stroke-width="3.5" pathLength="1" stroke-dasharray="{pass} 2"/></g>{/if}
    {/each}
    {#if p<.225}
      {@const k=Math.min(1,Math.floor(trim))}
      {@const f=trim-k}
      <g opacity={1-ease(p,.215,.225)}>{@render knife(mix(k?130:12,130,ease(f,.82,1)),-33+50*(part(f,.06,.68)-ease(f,.7,.87)),-89,.46)}</g>
    {:else if p<.545}
      {@const k=Math.min(2,Math.floor(peel))}
      {@const f=peel-k}
      {@const pass=ease(f,.09,.75)}
      <g transform="translate({13+115*(pass-ease(f,.78,1))} {(k-1)*(2+6*pass)-13*arc(ease(f,.78,1))}) rotate(76) scale(.86) translate(-2 -3)" opacity={ease(p,.225,.245)-ease(p,.53,.545)}>{@render peeler()}</g>
    {:else if p<.985}
      {@const k=Math.min(6,Math.floor(time))}
      {@const f=time-k}
      {@const down=part(f,.08,.68)-ease(f,.74,.92)}
      {@const y=-30+47*down}
      <g opacity={ease(p,.545,.56)-ease(p,.95,.985)}>{@render knife(mix(slices[k+1],slices[Math.min(k+2,7)],ease(f,.78,1))-.5*y,y,-75,.47)}</g>
    {/if}
  </g>
{/snippet}

{#snippet dice()}
  {@const slit=2*part(p,.025,.31)}
  {@const time=5*part(p,.34,.95)}
  {@render board()}
  <g transform="translate(155 119) scale(1.32)">
    <defs><g id="{id}-potato">{@render potato(true)}</g></defs>
    {#each bands.slice(1) as bottom,r (bottom)}
      {@const dy=4*((r>0?ease(slit,.71,.96):0)+(r>1?ease(slit,1.71,1.96):0))}
      {@const cy=(bottom+bands[r])/2}
      {@const contact=.06+.62*(bottom+dy+36)/70}
      {#each cols.slice(1) as right,c (right)}
        {@const at=Math.min(c,4)+contact}
        {@const free=ease(time,at,at+.18)}
        {@const mid=(cols[c]+right)/2}
        {@const small=(c===0||c===5)&&(r===0||r===2)}
        <clipPath id="{id}-cube{r}-{c}"><rect x={cols[c]} y={bands[r]} width={right-cols[c]} height={bottom-bands[r]}/></clipPath>
        <g transform="translate({(c-2.5)*5*free} {dy+(r-1)*2*free})">
          {#if free<1}<use href="#{id}-potato" clip-path="url(#{id}-cube{r}-{c})" opacity={1-free}/>{/if}
          {#if free>0}<g transform="translate({mid} {cy}) rotate({((r+c)%3-1)*7*free}) scale({small?.39:.57})" opacity={free}>{@render cube(r*6+c)}</g>{/if}
        </g>
      {/each}
    {/each}
    {#if p<.33}
      {@const k=Math.min(1,Math.floor(slit))}
      {@const f=slit-k}
      {@const reset=ease(f,.74,1)}
      <g opacity={1-ease(p,.305,.33)}><ChefKnife transform="translate({-36+74*(ease(f,.06,.71)-reset)} {bands[k+1]+4*k+19*reset*(1-k)-13*arc(reset)}) scale(-.52 .52) translate(48 22)"/></g>
    {:else if p<.985}
      {@const k=Math.min(4,Math.floor(time))}
      {@const f=time-k}
      <g opacity={ease(p,.33,.342)-ease(p,.95,.985)}>{@render knife(mix(cols[k+1],cols[Math.min(5,k+2)],ease(f,.82,1)),-36+70*(part(f,.06,.68)-ease(f,.73,.92)),-94,.37)}</g>
    {/if}
  </g>
{/snippet}

{#snippet halveAndPeel()}
  {@const split=ease(p,.123,.23)}
  {@const turn=ease(p,.16,.24)}
  {@const peel=2*part(p,.24,.445)}
  {@render board()}
  {#each sides as sign,i (sign)}
    {@const x=mix(160,i?219:113,split)}
    {@const off=ease(peel-i,.18,.79)}
    <g transform="translate({x} {mix(114,137,split)})">
      {#if turn<1}<clipPath id="{id}-half{i}"><rect x={i?0:-46} y="-44" width="46" height="92"/></clipPath><g transform="rotate({sign*18*split})" opacity={1-turn} clip-path="url(#{id}-half{i})">{@render bulb()}</g>{/if}
      {#if turn>0}<g transform="translate(-37 0)" opacity={turn}>{@render onionHalf()}
        <g transform="translate({sign*31*off} {19*off}) rotate({sign*42*off} 37 0) scale(1 {1-.59*off})" opacity={1-ease(p,.424,.45)}>
          <path d="M0 0 Q1 -25 20 -39 L37 -48 Q63 -35 73 -6 L74 0 Q54 4 38 3 Q25 4 0 0Z" fill="#be804b" stroke="#925f37"/><path d="M7 -1 Q12 -27 33 -41 M23 0 Q25 -23 36 -39 M52 0 Q50 -24 40 -38" fill="none" stroke="#e1a369" stroke-width="2"/>
        </g>
      </g>{/if}
    </g>
  {/each}
  {#if p<.23}<g opacity={1-ease(p,.15,.22)}>{@render knife(160,63+90*(ease(p,.02,.126)-ease(p,.14,.22)),-104,.43)}</g>
  {:else if p<.45}
    {@const k=Math.min(1,Math.floor(peel))}
    {@const f=peel-k}
    {@const lift=ease(f,.18,.79)}
    <g opacity={ease(p,.23,.25)-ease(p,.434,.45)}>{@render knife((k?219:113)+(k?1:-1)*34*lift,94+40*lift,12,.44)}</g>
  {/if}
{/snippet}

{#snippet sliceHalves()}
  {@render board()}
  <defs><g id="{id}-peeled">{@render onionHalf()}</g></defs>
  {#each sides as sign,h (sign)}
    {@const left=h?182:76}
    {@const t=7*part(p,.45+h*.247,.697+h*.247)}
    <g transform="translate({left} 137)">
      {#each onionPieces as i (i)}
        {@const at=Math.min(i,6)+.60}
        {@const lay=ease(t,at,at+.34)}
        {@const edge=i*9.25}
        {@const height=22+24*Math.sin(Math.PI*(i+.5)/8)}
        <g transform="translate({(i-3.5)*3*lay} {8*lay})">
          {#if lay<1}
            <clipPath id="{id}-layer{h}-{i}"><rect x={i===0?-2:edge} y="-51" width={i===0?11.25:i===7?11:9.25} height="61"/></clipPath>
            <use href="#{id}-peeled" clip-path="url(#{id}-layer{h}-{i})" opacity={1-lay}/>
          {/if}
          {#if lay>0}
            <g transform="translate({edge+4.625} {-height/2+3*(i%2)}) rotate({-72+6*(i%3)}) scale({height/33} {1.05*lay})" opacity={lay}>
              {@render onion(i,0,0)}
            </g>
          {/if}
        </g>
      {/each}
      {#if t>0 && t<7}
        {@const k=Math.floor(t)}
        {@const f=t-k}
        {@const down=ease(f,.02,.60)-ease(f,.66,.89)}
        <g opacity={ease(t,0,.12)-ease(t,6.85,7)}>{@render knife(9.25*(k+1+ease(f,.88,1)),-55+60*down,-89,.51)}</g>
      {/if}
    </g>
  {/each}
{/snippet}

{#if step===2}{@render wash()}
{:else if step===3}{@render carrotPrep()}
{:else if step===4}{@render dice()}
{:else if step===5}{#if p<.45}{@render halveAndPeel()}{:else}{@render sliceHalves()}{/if}{/if}
