<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import HotGrill from './CurryKebabs.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fruit, piece, middle, edges, space, cuts, grid, sides, seam, apartY } from './GrilledEggplantWithCoconutMilkFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const arc=(t:number)=>Math.sin(Math.PI*t);
  const grillAt=[[109,94],[172,94],[99,114],[184,114],[110,134],[172,134]];
  const strips=[[-23,-6],[-6,4],[4,23]];
  const cutX=(n:number)=>grid[n<3?0:1][0]+.77*edges[n%3+1];
</script>

{#snippet holes(x:number,y:number)}
  <g transform="translate({x} {y}) rotate(11)" fill="#422d40" stroke="none">
    {#each [-7,-2.4,2.4,7] as dx (dx)}<ellipse cx={dx} rx="1.5" ry="2.35"/><path d="M{dx-1.5} .8 q.5 2 1.7 1.7" fill="none" stroke="#dac0c6" stroke-width="1.05"/>{/each}
  </g>
{/snippet}

{#snippet prick()}
  {@const t=6*part(p,.035,.965)}
  {@const n=Math.min(5,Math.floor(t))}
  {@const f=t-n}
  {@const next=grid[Math.min(5,n+1)]}
  {@const roll=ease(f,.39,.61)}
  {@const travel=ease(f,.85,1)}
  {@const hit=ease(f,.04,.22)-ease(f,.29,.43)+ease(f,.54,.70)-ease(f,.77,.91)}
  {@render board()}
  {#each grid as pos,i (pos)}
    {@const local=part(t-i)}
    {@const rolled=ease(local,.39,.61)}
    <g transform="translate({pos[0]} {pos[1]-3*arc(rolled)}) rotate({-11*arc(rolled)}) scale(.78 {.62*(1-.18*arc(rolled))})">
      {@render fruit(id,0)}
      {#if local>=.22}<g opacity={1-.58*rolled}>{@render holes(-1,-5-4*rolled)}</g>{/if}
      {#if local>=.70}{@render holes(25,1)}{/if}
    </g>
  {/each}
  <g transform="translate({mix(grid[n][0]+mix(-.78,19.5,roll),next[0]-.78,travel)} {mix(grid[n][1]+mix(-3,1,roll),next[1]-3,travel)-25*(1-hit)}) rotate(-12) scale(.8)" opacity={1-ease(p,.945,.995)}>{@render fork()}</g>
{/snippet}

{#snippet grill()}
  {@const t=7*part(p,.04,.94)}
  {@const n=Math.min(6,Math.floor(t))}
  {@const f=t-n}
  {@const active=n%6}
  {@const pos=grillAt[active]}
  {@const next=grillAt[(n+1)%6]}
  {@const turn=ease(f,.20,.71)}
  {@const slide=ease(f,.78,1)}
  <HotGrill step={5} progress={1}/>
  {#each grillAt as loc,i (loc)}
    {@const roll=ease(t,i+.20,i+.71)+(i===0?ease(t,6.20,6.71):0)}
    {@const lift=Math.abs(Math.sin(Math.PI*roll))}
    {@const brown=ease(p,.07+i*.024,.75+i*.03)}
    <g transform="translate({loc[0]} {loc[1]-7*lift}) rotate({-18*lift}) scale(.52 {.46-.075*brown-.09*lift}) skewX({14*lift})">
      {@render fruit(id,brown)}
      {#if brown<1}<g opacity={1-brown}>{@render holes(24,1)}</g>{/if}
    </g>
  {/each}
  <g transform="translate({mix(pos[0]+5,next[0]+5,slide)} {mix(pos[1],next[1],slide)-6*arc(turn)-18*(1-ease(f,.01,.17))-19*ease(f,.74,.88)}) rotate({-6-17*arc(turn)}) scale(.72)" opacity={1-ease(p,.92,.975)}>{@render tongs(1-ease(f,.03,.20)+ease(f,.70,.83))}</g>
{/snippet}

{#snippet soak()}
  {@const lower=ease(p,.085,.51)}
  {@const x=mix(247,223,lower)}
  {@const y=mix(63,120,lower)}
  {@const cooling=1-ease(p,.36,.91)}
  <g transform="translate(160 119) scale(1.50 1.42)">{@render bowl()}</g>
  <ellipse cx="160" cy="119" rx="97" ry="20" fill="#9ac8cf" stroke="#78aeb9" stroke-width="1.25"/>
  <clipPath id="{id}-water"><ellipse cx="160" cy="119" rx="97" ry="20"/></clipPath>
  <!-- The near wall of the bowl hides any fruit below the front waterline. -->
  <clipPath id="{id}-inside"><path d="M0 0 H320 V119 H257 A97 20 0 0 1 63 119 H0Z"/></clipPath>
  <g clip-path="url(#{id}-inside)">
    {#each grid as _,i (i)}
      {@const last=i===5}
      <g transform="translate({last?x:94+i*26} {last?y:119-(i%3)*1.5}) rotate({last?mix(-20,63,lower):61+i%3*3}) scale(.43 .48)">{@render fruit(id,1)}</g>
    {/each}
  </g>
  <g clip-path="url(#{id}-water)">
    <path d="M62 116 Q87 120 102 117 T140 117 T178 119 T211 117 T257 119 V144 H62Z" fill="#b4e3e3" fill-opacity=".49" stroke="none"/>
    <path d="M76 120 q7 3 15 1 m17 -1 q5 3 12 1 m9 -3 q11 4 17 2 m17 0 q10 2 17 0 m7 2 q8 1 11 -1 m13 -2 9 -1" stroke="#e1f4ec" stroke-width="1.8" fill="none"/>
    {#each [0,1,2] as i (i)}
      {@const wave=part(p,.38+i*.09,.66+i*.095)}
      <ellipse cx="221" cy="119" rx={6+36*wave} ry={2+8*wave} stroke="#eef8ed" stroke-width="1.6" fill="none" opacity={arc(wave)}/>
    {/each}
  </g>
  {#each [-19,0,18] as dx,i (dx)}<path d="M{x+dx} {y-14} q-5 -7 0 -12 t0 -13" fill="none" stroke="#d7cebb" stroke-width="2" opacity={cooling*.75} transform="translate(0 {-2*Math.sin(p*15+i)})"/>{/each}
  {#if p<.72}<g transform="translate({x+3+22*ease(p,.53,.72)} {y-3-39*ease(p,.53,.72)}) scale(.86)" opacity={1-ease(p,.60,.72)}>{@render tongs(ease(p,.49,.59))}</g>{/if}
{/snippet}

{#snippet peel()}
  {@const t=3*part(p,.04,.94)}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@const pull=ease(f,.16,.66)}
  {@const discard=ease(f,.67,.84)}
  {@const returnToStart=ease(f,.84,1)*Number(n<2)}
  {@const start=[-51,-48,-22]}
  {@const bandY=[-10,-1,8]}
  {@const rip=mix(start[n],55,pull)}
  {@const jawX=mix(mix(151+1.34*rip,256,discard),151+1.34*start[Math.min(2,n+1)],returnToStart)}
  {@const jawY=mix(mix(128+bandY[n]*.95-20*pull,143+n*4,discard),128+bandY[Math.min(n+1,2)]*.95-17,returnToStart)}
  {@render board()}
  <g transform="translate(132 69) scale(1 .97)">{@render plate()}</g>
  {#each [0,1,2,3,4] as i (i)}<g transform="translate({86+23*i} {67+(i%2)*2}) rotate(-58) scale(.39 .43)"><use href="#{id}-flesh"/></g>{/each}
  <g transform="translate(151 128) scale(1.34 .95)">
    <use href="#{id}-flesh"/>
    {#each strips as band,i (band)}
      {@const a=ease(t,i+.16,i+.66)}
      {@const edge=a===0?-56:mix(start[i],55,a)}
      {#if a<1}<clipPath id="{id}-peel{i}"><rect x={edge} y={band[0]} width={60-edge} height={band[1]-band[0]}/></clipPath><use href="#{id}-burnt" clip-path="url(#{id}-peel{i})"/>{/if}
    {/each}
  </g>
  {#each strips as band,i (band)}
    {@const a=ease(t,i+.16,i+.66)}
    {@const away=ease(t,i+.67,i+.84)}
    {#if a>0}
      {@const origin=mix(151+1.34*mix(start[i],55,a),256,away)}
      {@const base=mix(128+.95*bandY[i],143+i*4,away)}
      <g transform="translate({origin} {base}) scale({a} {1-.38*away})" stroke-width="1.3">
        <path d="M0 0 Q-10 -2 -15 -10 Q-22 -22 -12 -24 Q-6 -26 0 -20 L1 -15 Q-8 -21 -10 -16 Q-11 -9 0 -5Z" fill="#534139" stroke="#42322d" transform="scale({1+.45*away} {1-.63*away})"/>
        <path d="M-13 -13 q-7 -10 -1 -10 l7 1" fill="none" stroke="#aa8c66" transform="scale({1+.45*away} {1-.63*away})"/>
      </g>
    {/if}
  {/each}
  <g transform="translate({jawX} {jawY-17*(1-ease(f,.015,.15))-12*arc(returnToStart)}) rotate(-12) scale(.69)" opacity={1-ease(p,.92,.99)}>{@render tongs(1-ease(f,.035,.16)+ease(f,.82,.89))}</g>
{/snippet}

{#snippet portion()}
  {@const lengthwise=3*part(p,.035,.40)}
  {@const row=Math.min(2,Math.floor(lengthwise))}
  {@const run=lengthwise-row}
  {@const tipX=mix(59,260,part(run,.09,.75))-201*ease(run,.79,1)}
  {@const tipY=grid[row*2][1]+.59*seam-13*(1-ease(run,0,.09))+29*ease(run,.80,1)-12*ease(run,.76,.84)}
  {@const t=6*part(p,.43,.95)}
  {@const n=Math.min(5,Math.floor(t))}
  {@const f=t-n}
  {@const down=part(f,.085,.69)-ease(f,.72,.90)}
  {@render board()}
  {#each grid as pos,i (pos)}
    {@const column=i%2}
    {@const r=Math.floor(i/2)}
    {@const blade=mix(59,260,part(lengthwise-r,.09,.75))}
    {@const split=ease(blade,pos[0]+.77*52,pos[0]+.77*57)}
    <g transform="translate({pos[0]} {pos[1]})">
      {#if split===0}
        <g transform="scale(.77 .59)">
          <use href="#{id}-flesh"/>
          {#if lengthwise>r}<path d="M-50 {seam} H{(blade-pos[0])/.77}" clip-path="url(#{id}-outline)" stroke="#a98859" stroke-width="1.8"/>{/if}
        </g>
      {:else}
        {#each sides as h (h)}
          {@const contact=.085+.605*(pos[1]+apartY(h)+.59*(h?19:seam)-74)/93}
          {@const done=Math.max(0,Math.min(3,Math.floor(t-3*column-contact)+1))}
          <g transform="translate(0 {apartY(h)*split}) scale(.77 .59)">
            {#if done<3}
              <clipPath id="{id}-uncut{i}-{h}"><rect x={edges[done]} y="-24" width={60-edges[done]} height="50"/></clipPath>
              <use href="#{id}-half{h}" clip-path="url(#{id}-uncut{i}-{h})"/>
            {/if}
            {#each cuts as k (k)}{#if k<done || done===3}
              {@const at=3*column+Math.min(2,k)+contact}
              {@const apart=ease(t,at,at+.18)}
              <g transform="translate({middle(k)+space(k)*apart} 0)">{@render piece(id,k,h,apart)}</g>
            {/if}{/each}
          </g>
        {/each}
      {/if}
    </g>
  {/each}
  {#if p<.42}
    <g opacity={1-ease(p,.394,.42)}><ChefKnife transform="translate({tipX} {tipY}) scale(-.4 .4) rotate(-16) translate(48 22)"/></g>
  {:else}
    <g opacity={ease(p,.42,.45)-ease(p,.95,.99)}><ChefKnife transform="translate({mix(cutX(n),cutX(Math.min(n+1,5)),ease(f,.82,1))} {74+93*down}) rotate(-106.5) scale(.52) translate(48 22)"/></g>
  {/if}
{/snippet}

{#if step===1}{@render prick()}{:else if step===2}{@render grill()}{:else if step===3}{@render soak()}{:else if step===4}{@render peel()}{:else if step===5}{@render portion()}{/if}
