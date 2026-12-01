<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { batches, center, dish, foodDefs, leafBit, olive, plumBit, ring, salad, xAt, yAt } from './MediterraneanPastaSaladFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const ready=[[69,102],[93,103],[217,102],[247,102],[66,143],[95,143],[219,143],[251,143]];
  const leaves=[[70,62,-18],[126,46,16],[186,53,-13],[244,63,18]];
  const ends=[11,0,-11];
  const plateSites=[[217,107],[233,106],[247,106],[263,106],[277,109],[217,123],[234,123],[250,124],[267,124],[281,125],[232,140],[253,141]];
</script>

{#snippet quarter()}
  {@const opened=ease(p,.215,.275)}
  {@const across=ease(p,.33,.495)}
  {@const setup=ease(p,.58,.73)}
  {@const away=ease(p,.92,1)}
  {@const a=.33*setup}
  {@const k=mix(1,.49,setup)}
  {@const bx=160-78*setup-155*away}
  {@const by=120-63*setup-36*away}
  <g transform="translate(0 {142*(1-setup)})">{@render dish()}</g>
  <g transform="translate({bx} {by}) rotate({a*180/Math.PI}) scale({k}) translate(-160 -120)">{@render board()}</g>
  {#each batches.tomato as s (s.i)}
    {@const focal=s.i<4}
    {@const sign=s.i%4<2?-1:1}
    {@const split=focal?ease(across,sign>0?.25:.78,sign>0?.44:.97):1}
    {@const side=s.i%2===0?-1:1}
    {@const cx=focal?151+center(s.i)+sign*9*opened:ready[s.i-4][0]}
    {@const cy=focal?120+side*(10+7*split):ready[s.i-4][1]}
    {@const angle=focal?sign*side*9*split:(s.i%2?34:-29)}
    {@const send=.767+s.order*.078}
    {@const glide=ease(p,send-.046,send)}
    {@const fall=part(p,send,send+.085)}
    {@const dx=mix(cx-160,125,glide)*k}
    {@const dy=mix(cy-120,33,glide)*k}
    <g transform="translate({mix(bx+dx*Math.cos(a)-dy*Math.sin(a),xAt(s),fall)} {mix(by+dx*Math.sin(a)+dy*Math.cos(a),yAt(s),fall*fall)}) rotate({mix(angle+a*180/Math.PI,s.angle,fall)}) scale({mix(k,1.03,fall)} {mix(k,.81,fall)})">{@render plumBit(id,s.i,focal?opened:1,split)}</g>
  {/each}
  {#if p<.30}
    {@const stroke=ease(p,.045,.215)}
    {@const lift=ease(p,.235,.30)}
    <g opacity={1-lift}><ChefKnife transform="translate(151 {95+47*stroke-30*lift}) rotate(-105) scale(.65) translate(48 22)" /></g>
  {:else if p<.58}
    {@const lift=ease(p,.51,.58)}
    <g opacity={ease(p,.30,.33)*(1-lift)}><ChefKnife transform="translate({192-76*across} {120-24*lift}) rotate(-15) scale(.70) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet slice()}
  {@const t=3*part(p,.035,.53)}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@const done=t>=2.55?3:t>=1.55?2:t>=.55?1:0}
  {@const tip=ease(p,.55,.72)}
  {@const retire=ease(p,.92,1)}
  {@const bx=103+37*tip-115*retire}
  {@const by=123-45*tip-35*retire}
  {@const a=.33*tip}
  <g transform="translate({bx} {by}) rotate({a*180/Math.PI}) scale(.67 .92) translate(-160 -120)" opacity={1-retire}>{@render board()}</g>
  <g transform="translate(247 124) scale(.67 1.15)">{@render plate()}</g>
  {#each batches.olive as s (s.i)}
    {@const focal=s.i>=8}
    {@const idx=Math.max(0,s.i-8)}
    {@const contact=(Math.min(2,idx)+.55)/3*.495+.035}
    {@const spread=ease(p,contact,contact+.055)}
    {@const start=101+[16.5,5.5,-5.5,-16.5][idx]}
    {@const release=.755+idx*.021}
    {@const slide=ease(p,release-.065,release)}
    {@const fall=focal?part(p,release,release+.09):1}
    {@const dx=mix(start-103+(12-idx*6)*spread,81,slide)}
    {@const dy=mix(-2,20,slide)}
    {#if !focal || p>=contact}
      <g transform="translate({mix(bx+dx*Math.cos(a)-dy*Math.sin(a),plateSites[s.i][0],fall)} {mix(by+dx*Math.sin(a)+dy*Math.cos(a),plateSites[s.i][1],fall*fall)}) rotate({mix(a*180/Math.PI,s.angle,fall)}) scale({mix(1,.7,fall)})">{@render ring(s.i,focal?spread:1)}</g>
    {/if}
  {/each}
  {#if done<3}
    {@const end=done===0?24:ends[done-1]}
    <g transform="translate(101 121)"><clipPath id="{id}-olive"><rect x="-25" y="-15" width={25+end} height="30" /></clipPath>
      <g clip-path="url(#{id}-olive)">{@render olive()}</g>
      {#if done>0}<path d="M{end} -10 q-3 10 0 21" stroke="#d5d98b" stroke-width="2" fill="none" />{/if}
    </g>
  {/if}
  {#if t<3}
    {@const pass=ease(f,.11,.55)}
    {@const lift=ease(f,.60,.94)}
    <g opacity={1-lift}><ChefKnife transform="translate({101+ends[n]} {mix(98,134,pass)-24*lift}) rotate(-105) scale(.74) translate(48 22)"/></g>
  {/if}
{/snippet}

{#snippet tear()}
  {@render dish()}{@render salad(id,0)}
  {#each batches.basil as s (s.i)}
    {@const source=leaves[Math.floor(s.i/2)]}
    {@const dir=s.i%2?1:-1}
    {@const start=.06+.155*Math.floor(s.i/2)}
    {@const tear=ease(p,start,start+.11)}
    {@const fall=ease(p,start+.077+(s.i%2)*.024,start+.30+(s.i%2)*.024)}
    {@const angle=source[2]*Math.PI/180}
    {@const gap=(9+8*tear)*dir}
    <g transform="translate({mix(source[0]+gap*Math.cos(angle),xAt(s),fall)} {mix(source[1]+gap*Math.sin(angle)+tear*dir*2,yAt(s),fall*fall)}) rotate({mix(source[2]+dir*12*tear,s.angle,fall)}) scale({mix(1,.6,fall)})">{@render leafBit(id,s.i)}</g>
  {/each}
{/snippet}

{@render foodDefs(id)}
{#if step===4}{@render quarter()}{:else if step===5}{@render slice()}{:else if step===6}{@render tear()}{/if}
