<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { cupPour } from './PancakeBatter.svelte';
  import { tongs, shaker } from './KatsuCoating.svelte';
  import { sites, strip } from './MejadraKitchen.svelte';
  import { tornLeaf, nutBit, orangeBit, cheeseBit, lemonSqueeze, basket, leaves, jar, lid } from './TarbesSaladFood.svelte';

  let { step, progress: t }: {step: number; progress: number} = $props();
  const id = $props.id();
  const garnishes = sites(28);
  const groups = [leaves,...[0,1,2,3].map(k=>garnishes.filter(s=>s.i%4===k))];
  const ware = [40,100,160,220,280];
  const portionIndices = groups.map((group,k)=>group.map((_,j)=>(k+j)%4));
  const jarWall = 'M-21 -77 H21 V-67 Q31 -61 31 -55 V-8 Q31 -2 25 -2 H-25 Q-31 -2 -31 -8 V-55 Q-31 -61 -21 -67Z';

  function xPos(k: number,x: number) { return x*(k ? 76 : 79); }
  function yPos(k: number,x: number,y: number) { return y*(k ? 15 : 17) - (k ? 8 : 5) - 6*(1-x*x); }
</script>

{#snippet food(k: number, i: number, shine = 0)}
  {#if k===0}{@render tornLeaf(i)}{:else if k===1}<g transform="scale(.86)">{@render strip(i,1)}</g>{:else if k===2}{@render nutBit(i)}{:else if k===3}{@render orangeBit(i)}{:else}{@render cheeseBit()}{/if}
  {#if shine>0}<path d="M-6 -3 q4 -2 8 -1" stroke={k===0 ? '#d9bf70' : '#efd189'} stroke-width="2.3" fill="none" opacity={shine*.9} />{/if}
{/snippet}

{#snippet saladBowl(x = 160, scale = 1)}
  <g transform="translate({x} 131) scale({scale*1.41} {scale*1.05})">{@render bowl()}</g>
{/snippet}

{#snippet assembly()}
  {@const time = part(t,.015,.96)*5}
  {@render saladBowl()}
  {#each groups as group,k (group)}
    {@const f = part(time-k)}
    {@const tilt = ease(f,.08,.28)-ease(f,.72,.92)}
    {@const side = k<3 ? 1 : -1}
    {@const a = side*tilt*.75}
    {@const come = ease(f,.01,.23)-ease(f,.78,1)}
    {@const cx = ware[k] + (160-ware[k])*.50*come}
    {@const cy = 59-10*come}
    <g transform="translate({cx} {cy}) rotate({a*180/Math.PI}) scale(.36 .42)">
      {#if k===0}{@render basket()}{:else}{@render bowl()}{/if}
    </g>
    {#each group as site,j (site.i)}
      {@const release = .24+.34*j/(group.length-1)}
      {@const slide = ease(f,release-.14,release)}
      {@const drop = part(f,release,release+.29)}
      {@const lx = mix(site.x*18,side*24,slide)}
      {@const ly = mix(-3+site.y*3,0,slide)}
      {@const x = cx+lx*Math.cos(a)-ly*Math.sin(a)}
      {@const y = cy+lx*Math.sin(a)+ly*Math.cos(a)}
      <g transform="translate({mix(x,160+xPos(k,site.x),drop)} {mix(y,131+yPos(k,site.x,site.y),drop*drop)}) rotate({site.angle+(1-drop)*a*57}) scale({mix(.49,1,drop)})">
        {@render food(k,j)}
      </g>
    {/each}
  {/each}
{/snippet}

{#snippet dressing()}
  {@const oil = ease(t,.033,.146)}
  {@const vinegar = ease(t,.157,.266)}
  {@const mustard = part(t,.26,.45)}
  {@const fall = ease(mustard,.29,.68)}
  {@const season = part(t,.40,.56)}
  {@const seal = ease(t,.55,.63)}
  {@const shaking = part(t,.63,.94)}
  {@const shake = Math.sin(shaking*Math.PI*10)*Math.sin(shaking*Math.PI)}
  {@const blend = ease(shaking,.04,.89)}
  <g transform="translate({160+30*shake} {166-8*Math.abs(shake)}) rotate({26*shake} 0 -43)">
    {@render jar(oil,vinegar,blend,shake,fall)}
    {#if seal>0 || t>=.5}<g transform="translate({45*(1-seal)} {-78-68*(1-seal)}) rotate({18*(1-seal)})" opacity={ease(t,.50,.55)}>{@render lid()}</g>{/if}
  </g>
  {#each ['#c5ad46','#613c33'] as color,k (color)}
    {@const begin = k===0 ? 0 : .125}
    {#if t>=begin && t<begin+.20}
      <!-- Mirror the oil jug, keeping its spout above the same open neck. -->
      <g transform={k===0 ? 'translate(310 0) scale(-1 1)' : ''}>
        {@render cupPour(part(t,begin,begin+.20),k===0 ? 158 : 169,160-31*oil-16*vinegar,color,k===0 ? .8 : .4,100-31*oil-16*vinegar)}
      </g>
    {/if}
  {/each}
  {#if t>=.26 && mustard<1}
    {@const out = ease(mustard,.65,1)}
    <g transform="translate({152-86*out} {63-43*out}) rotate({-45*ease(mustard,.08,.35)}) scale(-.71 .71)">{@render spoon()}</g>
    <g transform="translate(152 {mix(62,115,fall*fall)}) scale({1-.6*fall} {1-.59*fall})" opacity={1-ease(mustard,.68,.85)}>
      <path d="M-8 1 q0 -4 3 -5 q3 -4 6 0 q5 -2 7 3 q-2 5 -9 5Z" fill="#b58a3d" stroke="#846232" stroke-width="1.2" />
      <path d="M-5 0 h1 m3 -2 1 0 m2 3 h1" stroke="#f2cb75" stroke-width="2" />
    </g>
  {/if}
  {#if t>=.30 && t<.46}{@render lemonSqueeze(part(t,.30,.46),172,60,117,.7)}{/if}
  {#if season>0 && season<1}
    <g opacity={ease(season,0,.1)-ease(season,.83,1)}>
      {@render shaker(147,false,season)}{@render shaker(170,true,season)}
      {#each [0,1,2,3,4,5,6,7,8,9] as n (n)}
        {@const drop = (season*2+n*.143)%1}
        <circle cx={(n%2 ? 170 : 147)+2*Math.sin(n+drop*4)} cy={66+drop*49} r="1.25" fill={n%2 ? '#403a32' : '#fff3d4'} stroke="none" />
      {/each}
    </g>
  {/if}
{/snippet}

{#snippet decant()}
  {@const tip = ease(t,.015,.102)-ease(t,.242,.31)}
  {@const drain = ease(t,.097,.241)}
  {@const out = ease(t,.252,.36)}
  {@const a = -118*tip}
  {@const rad = a*Math.PI/180}
  {@const scale = .62}
  {@const x = 172+72*(1-tip)+100*out}
  {@const y = 55-20*out}
  {@const head = part(t,.094,.127)}
  {@const tail = part(t,.218,.254)}
  {#if out<1}
    <g transform="translate({x} {y}) rotate({a}) scale({scale}) translate(23 78)">
      {@render jar(0,0,1)}
      <clipPath id="{id}-pour-glass"><path d={jarWall} /></clipPath>
      {#if drain<1}
        {@const level = mix(31*Math.cos(rad)+18*Math.sin(rad),3,drain)}
        <g clip-path="url(#{id}-pour-glass)">
          <!-- A horizontal liquid surface in world space, even with the jar nearly inverted. -->
          <g transform="translate(-23 -78) rotate({-a})">
            <rect x="-110" y={level} width="220" height="140" fill="#a47541" stroke="none" />
            {#each garnishes as s (s.i)}<circle cx={s.x*57} cy={level+2+(1+s.y)*22} r="1.45" fill={s.i%3 ? '#d6ae6a' : '#5d4a36'} stroke="none" />{/each}
          </g>
        </g>
      {/if}
    </g>
    {#if head>tail}
      <path d="M{x} {y} Q{x-7} 69 {x-9} 117" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} fill="none" stroke="#a77a43" stroke-width="5.1" />
    {/if}
  {/if}
{/snippet}

{#snippet serve()}
  {@const pour = ease(t,.122,.247)}
  {@const toss = part(t,.27,.59)}
  {@const turn = toss*1.54*Math.PI}
  {@const swing = Math.sin(toss*4*Math.PI)}
  {@const move = ease(t,.57,.70)}
  {@const cx = mix(160,77,move)}
  {@const scale = mix(1,.70,move)}
  {@const plateX = mix(426,225,move)}
  {@const serveTime = part(t,.695,.965)*2}
  {@render saladBowl(cx,scale)}
  {#if move>0}<g transform="translate({plateX} 146) scale(1.13 1.05)">{@render plate()}</g>{/if}
  {#each groups as group,k (group)}
    {#each group as site,j (site.i)}
      {@const xx = site.x*Math.cos(turn)-site.y*Math.sin(turn)}
      {@const yy = site.y*Math.cos(turn)+site.x*Math.sin(turn)}
      {@const x = cx+xPos(k,xx)*scale}
      {@const y = 131+yPos(k,xx,yy)*scale-23*Math.max(0, swing*xx)*Math.sin(toss*Math.PI)}
      {@const batch = portionIndices[k][j]}
      {@const lift = batch<2 ? ease(serveTime,batch+.05,batch+.68) : 0}
      {@const grip = batch<2 ? ease(serveTime,batch,batch+.2)-ease(serveTime,batch+.53,batch+.82) : 0}
      {@const destX = plateX+xx*49}
      {@const destY = 142+yy*11-6*(1-xx*xx)}
      {@const coat = Math.max(pour*Math.max(0,1-Math.hypot((site.x*76-5)/48,site.y/1.1)),ease(toss,.05,.91))}
      <g transform="translate({mix(x,destX,lift)+(cx-x)*grip*.85} {mix(y,destY,lift)-47*Math.sin(lift*Math.PI)}) rotate({site.angle+turn*13+17*grip}) scale({mix(scale,.78,lift)})">
        {@render food(k,j,coat)}
      </g>
    {/each}
  {/each}
  {#if t<.36}{@render decant()}{/if}
  {#if t>.25 && t<.65}
    {@const reach = ease(t,.25,.31)-ease(t,.58,.65)}
    {#each [-1,1] as side (side)}
      <g transform="translate({160+side*(45+19*Math.cos(toss*4*Math.PI))} {121-12*side*swing-66*(1-reach)}) scale({side*.8} .8)" opacity={reach}>{@render tongs(.46+.42*side*swing)}</g>
    {/each}
  {/if}
  {#if t>.68 && t<.99}
    {@const n = Math.min(1,Math.floor(serveTime))}
    {@const f = serveTime-n}
    {@const carry = ease(f,.05,.68)}
    {@const back = ease(f,.76,1)}
    {@const enter = ease(t,.68,.704)-ease(t,.95,.99)}
    <g transform="translate({mix(mix(cx,plateX,carry),cx,n===0 ? back : 0)} {mix(124,137,carry)-47*Math.sin(carry*Math.PI)-47*Math.sin(back*Math.PI)-38*(1-enter)}) scale(.75)" opacity={enter}>
      {@render tongs(1-ease(f,0,.14)+ease(f,.59,.78))}
    </g>
  {/if}
{/snippet}

{#if step===11}{@render assembly()}{:else if step===12}{@render dressing()}{:else if step===13}{@render serve()}{/if}
