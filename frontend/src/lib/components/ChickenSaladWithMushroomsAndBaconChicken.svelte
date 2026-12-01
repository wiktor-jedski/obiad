<svelte:options namespace="svg" />

<script lang="ts">
  import { pot, meat, bubbles } from './AjiFood.svelte';
  import { burner, fork } from './CarbonaraFood.svelte';
  import { board, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { pourWater, sites, minutes } from './MejadraKitchen.svelte';
  import { steam } from './ChickenCouscousTools.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import ChickenBreast, { breastOutline } from './ChickenBreast.svelte';
  let {step, progress:p}: {step:number; progress:number} = $props();
  const id = $props.id();
  const salt = sites(18);
  // Both sides of a tear share an edge until the two forks pull apart.
  const xs = Array.from({length:29}, (_,i)=> -64+i*4.6);
  const seams = Array.from({length:13}, (_,i)=>{
    const q=-53+i*8.75;
    return {
      split:Math.round((64+.65*q)/4.6)+(i%3)-1,
      points:xs.map(x=>`${x},${q-.31*x+1.6*Math.sin(x*.13+q*.17)+.9*Math.sin(x*.49+q*.03)}`)
    };
  });
  const shreds = seams.slice(0,-1).flatMap((seam,i)=>[false,true].map(right=>{
    const side=(s:typeof seam)=>right?s.points.slice(s.split):s.points.slice(0,s.split+1);
    const top=side(seam), bottom=side(seams[i+1]);
    return {i,right,key:2*i+Number(right),top:top.join(' '),outline:[...top,...bottom.reverse()].join(' ')};
  }));
  const grips=[[-38,-33],[-21,-13],[-8,8],[17,32]];
</script>

<defs>
  <!-- Poaching makes the cooked flesh pale, without giving it a seared crust. -->
  <filter id="{id}-poached" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".74 0 0 0 .24  0 .65 0 0 .36  0 0 .59 0 .39  0 0 0 1 0"/></filter>
</defs>

{#snippet breast(cooked:number)}
  {#if cooked<1}{@render meat(0)}{/if}
  {#if cooked>0}<g opacity={cooked} filter="url(#{id}-poached)">{@render meat(1)}</g>{/if}
{/snippet}
{#snippet pan(hot:number)}
  {@render burner(160,177,hot)}{@render pot('#858c86',false)}
{/snippet}
{#snippet water(level:number)}
  {#if level>0}
    <ellipse cx="160" cy={121-5*level} rx={79*Math.sqrt(level)} ry={16*level} fill="#9fc8cc" fill-opacity=".57" stroke="none"/>
    <path d="M94 118 q10 7 31 8 m73 -2 q17 -1 28 -7" fill="none" stroke="#d7e8dc" stroke-width="1.7" opacity={level}/>
  {/if}
{/snippet}

{#if step===1 || step===2}
  {@const fill=step===1?ease(p,.12,.43):1}
  {@const boiling=step===1?ease(p,.53,.9):1-.77*ease(p,.26,.43)}
  {@const fire=step===1?ease(p,.43,.65):1-.68*ease(p,.26,.43)}
  {@const cooked=step===1?.1*boiling:.1+.9*ease(p,.31,.93)}
  {@render pan(fire)}
  {#if fill>0}<ellipse cx="160" cy={121-5*fill} rx={79*Math.sqrt(fill)} ry={16*fill} fill="#a7c7c7" stroke="none"/>{/if}
  <g transform="translate(153 {115-1.6*boiling*Math.sin(p*32)}) scale(1.11 .64)">{@render breast(cooked)}</g>
  {@render water(fill)}{@render bubbles(p,boiling)}
  {#if boiling>0}<g opacity={.78*boiling}>{@render steam(141,88,p)}</g>{/if}
  {#if step===1}{@render pourWater(part(p,0,.60),190,116)}
  {:else}
    {@const tip=ease(p,.02,.1)}
    {@const leave=ease(p,.22,.33)}
    {#if leave<1}<g transform="translate({173+47*leave} {62-24*leave}) rotate({-31*tip}) scale(.67)" opacity={1-leave}>{@render spoon()}</g>{/if}
    {#each salt as s (s.i)}
      {@const fall=part(p,.083+.005*s.i,.19+.005*s.i)}
      {#if fall<1}<circle cx={mix(172+6*s.x,168+22*s.x,fall)} cy={mix(60+3*s.y,115+6*s.y,fall*fall)} r="1.55" fill="#fffbea" stroke="#c2b9a2" stroke-width=".58"/>{/if}
    {/each}
    <g opacity={ease(p,.32,.49)}>{@render minutes(15,236,58)}</g>
  {/if}
{:else if step===3}
  {@const frame=ease(p,.015,.22)}
  {@const scale=mix(1,.79,frame)}
  {@const cx=mix(160,92,frame)}
  {@const sx=cx-7*scale}
  {@const py=mix(116,111,frame)}
  {@const lift=ease(p,.26,.41)}
  {@const travel=ease(p,.39,.61)}
  {@const land=ease(p,.57,.68)}
  {@const out=ease(p,.68,.80)}
  {@const x=mix(sx,232,travel)}
  {@const y=py-44*lift+65*land}
  <g transform="translate({cx} {py}) scale({scale}) translate(-160 -116)">{@render pan(0)}<ellipse cx="160" cy="116" rx="79" ry="16" fill="#afd1ce" stroke="none"/></g>
  <g transform="translate({mix(407,231,frame)} 136) scale(.91 .94)">{@render plate()}</g>
  <g transform="translate({x} {y}) scale({mix(1.11*scale,1.2,travel)} {mix(.64*scale,1.0,travel)})">{@render breast(1)}</g>
  <g transform="translate({cx} {py}) scale({scale}) translate(-160 -116)" opacity={1-lift}>{@render water(1)}</g>
  {#if p<.55 && p>.28}{#each [-13,4,14] as d,i (d)}
    {@const drip=(p*8+i*.31)%1}
    <ellipse cx={x+d} cy={mix(y+11,py,drip)} rx="1.2" ry="2.1" fill="#97bfc4" stroke="none" opacity={Math.sin(Math.PI*drip)*(1-travel)}/>
  {/each}{/if}
  {#if p<.81}
    {@const down=ease(p,.06,.26)}
    <g transform="translate({x+32*out} {y-34*(1-down)-45*out}) scale(.81)" opacity={down*(1-out)}>{@render tongs(1-down+out)}</g>
  {/if}
  <g opacity={1-ease(p,.69,.97)}>{@render steam(x,y-16,p)}</g>
{:else if step===4}
  {@const clock=4*part(p,.035,.94)}
  {@const k=Math.min(3,Math.floor(clock))}
  {@const f=clock-k}
  {@const grip=ease(f,.04,.22)-ease(f,.72,.89)}
  {@const tug=ease(f,.23,.69)}
  {@const reset=ease(f,.76,1)}
  {@const next=grips[Math.min(3,k+1)]}
  {@const fx=mix(grips[k][0],next[0],reset)}
  {@const q=mix(grips[k][1],next[1],reset)}
  {@render board()}
  <g transform="translate(166 122) scale(1.05)">
    <defs>
      <g id="{id}-breast" transform="translate(-153 -122)" filter="url(#{id}-poached)"><ChickenBreast cooked/></g>
      <clipPath id="{id}-flesh"><path d={breastOutline} transform="translate(-153 -122)"/></clipPath>
    </defs>
    {#each shreds as s (s.key)}
      {@const group=Math.floor(s.i/3)}
      {@const loose=ease(clock,group+.23+.014*(s.i%3),group+.69)}
      {@const dx=(s.right?17+4*(s.i%3):-48-7*(s.i%3))*loose}
      {@const dy=((5.5-s.i)*.95+(s.i%3-1)*6+(s.right?3:-3))*loose}
      {@const angle=((s.i*13+(s.right?7:0))%29-14)*loose}
      <clipPath id="{id}-shred{s.key}"><polygon points={s.outline}/></clipPath>
      <g transform="translate({dx} {dy}) rotate({angle} {grips[group][0]+(s.right?23:-12)} {grips[group][1]})">
        <g clip-path="url(#{id}-shred{s.key})">
          <use href="#{id}-breast"/>
          {#if loose>0}<g clip-path="url(#{id}-flesh)" opacity={loose}>
            <polygon points={s.outline} fill="none" stroke="#ad896c" stroke-width="2.1"/>
            <polyline points={s.top} transform="translate(0 2.4)" fill="none" stroke="#fff1d7" stroke-width="1.5"/>
          </g>{/if}
        </g>
      </g>
    {/each}
    {#if p<.99}
      {@const depart=ease(p,.935,.99)}
        {@const pull=tug*(1-reset)}
      <g opacity={1-depart}>
        <g transform="translate({fx-53*pull} {q-.31*fx-3*pull-17*(1-grip)-25*depart}) scale(-.84 .84)">{@render fork()}</g>
        <g transform="translate({fx+17+19*pull} {q-.31*(fx+17)+3*pull-14*(1-grip)-29*depart}) scale(.84)">{@render fork()}</g>
      </g>
    {/if}
  </g>
{/if}
