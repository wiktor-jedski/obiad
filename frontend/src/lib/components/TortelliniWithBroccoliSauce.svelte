<svelte:options namespace="svg" />

<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pan, clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bubbles, cupPour } from './OssobucoFood.svelte';
  import { steam } from './PierogiFood.svelte';
  import { seasoning } from './PorkChopsInMustardCreamSauceFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { bowl, spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { cream, water, morsel, sauceSurface, vegetables, tortellini } from './TortelliniWithBroccoliFood.svelte';

  let { step, progress:p }: { step:number; progress:number } = $props();
  const lightBroth='#e1ca95';
  const sugar=sites(10);
  const sources=[vegetables,tortellini];
  const id=$props.id();
</script>

{@render burner(160,182,step===14?.22:.48)}
{@render pan(160,113,'#756d60')}
{#if step===10 || step===11}
  {@const stock=step===10}
  {@const flow=ease(p,.23,.81)}
  {@const t=part(p,.01,.98)}
  {@const enter=ease(t,0,.10)}
  {@const leave=ease(t,.90,.995)}
  {@const angle=t*Math.PI*(stock?9:4)}
  {@const x=164+41*Math.sin(angle)}
  {@const y=113+8*Math.cos(angle)-25*(1-enter+leave)}
  <defs><clipPath id="{id}-rim"><ellipse cx="160" cy="113" rx="80.6" ry="18.4" /></clipPath></defs>
  {#if stock}
    <ellipse cx="160" cy="114" rx="79" ry="17.2" fill="#e9b64d" stroke="#d5a94b" stroke-width="1.25" />
    <g transform="translate(160 113)"><path d="M-74 -1Q-68 -12 -41 -11Q-19 -19 6 -14Q32 -17 49 -10Q73 -9 76 1Q76 9 50 12Q20 19 -3 14Q-31 19 -47 11Q-76 10 -74 -1Z" fill="#e2b568" stroke="#bf995e" stroke-width="1.25" />
      <path d="M-62 0q14 -9 35 -7m21 14q24 2 44 -4m-20 -11q15 -1 25 3" fill="none" stroke="#ebc382" stroke-width="2.7" /></g>
  {:else}<g transform="translate(160 113)">{@render sauceSurface(lightBroth,.5)}</g>{/if}
  <g clip-path="url(#{id}-rim)">
    {#if flow>0}<g transform="translate({mix(138,160,flow)} 113) scale({Math.sqrt(flow)})">{@render sauceSurface(stock?lightBroth:cream,flow)}</g>{/if}
    {#if p>.23 && p<.91}
      {@const swirl=(ease(p,.23,.36)-ease(p,.74,.91))}
      <g transform="translate(160 113)" opacity={swirl} fill="none">
        <path d="M-29 -2 Q-15 {-15+2*Math.cos(angle)} 12 -6 T47 -4 Q59 5 31 9 Q9 13 -9 8 Q-30 4 -39 7" stroke={stock?'#eeddb4':'#fff9e7'} stroke-width={stock?2.3:3.9} />
        <path d="M-4 -1 Q10 6 28 1" stroke={stock?'#c2a66f':'#dcc392'} stroke-width="1.8" />
      </g>
    {/if}
  </g>
  {#if p<.98}<g opacity={1-ease(p,.87,.98)}>{@render cupPour(p,118,53,138,113,stock?water:'#fffaeb',stock?.5:1,.88)}</g>{/if}
  {#if leave<1}<g opacity={enter*(1-leave)}>
    {#if stock}<g transform="translate({x} {y-1}) rotate({20+14*Math.sin(angle)})"><BalloonWhisk /></g>
    {:else}<WoodenSpoon {x} {y} angle={21+17*Math.sin(angle)} />{/if}
  </g>{/if}
{:else}
  <g transform="translate(160 113)">{@render sauceSurface(cream)}</g>
  {#if step===12}
    {@const first=part(p,.03,.35)}
    {@const second=part(p,.56,.91)}
    {@const t=p<.49?first:second}
    {@const contact=ease(t,0,.12)-ease(t,.86,1)}
    {@const phase=2*Math.PI*t}
    {@render bubbles(p,160,113,72,13,.64)}
    <g transform="translate(151 96)">{@render steam(p,.65)}</g>
    {@render clock(254,66,'5′',ease(p,.06,.95))}
    {#if contact>0}
      <path d="M{159+33*Math.cos(phase)} {113+6*Math.sin(phase)} q-9 4 -18 1" fill="none" stroke="#d7c299" stroke-width="2" opacity={contact} />
      <g opacity={contact}><WoodenSpoon x={159+42*Math.cos(phase)} y={113+6*Math.sin(phase)-21*(1-contact)} angle={23+14*Math.sin(phase)} /></g>
    {/if}
  {:else if step===13}
    {@const season=part(p,.01,.49)}
    {#if p<.62}<g opacity={1-ease(p,.43,.62)}>{@render seasoning(season,'salt',136,113,34)}</g>{/if}
    {@const reach=ease(p,.45,.62)}
    {@const pour=ease(p,.62,.86)}
    {@const retreat=ease(p,.85,.98)}
    {@const sugarX=mix(252,175,reach)}
    {@const sugarY=mix(70,58,reach)-9*Math.sin(Math.PI*reach)}
    {#if p>.35 && p<.99}<g opacity={ease(p,.35,.45)*(1-retreat)}>
      <g transform="translate(253 73) scale(.43)">{@render bowl()}<path d="M-55 1 Q-46 -7 -36 -6 Q-21 -18 -4 -13 Q13 -18 26 -9 Q42 -9 54 1 Q17 14 -33 9Z" fill="#fcf4da" stroke="#d5c7a6" /></g>
      <g transform="translate({sugarX+25*retreat} {sugarY-16*retreat}) rotate({-14+52*pour}) scale(.68)">{@render spoon()}
        <path d="M-9 0 Q-6 -6 -3 -5 Q0 -8 3 -6 Q7 -7 8 -4 Q4 1 -4 2Z" fill="#fff9e6" stroke="#c5b999" opacity={1-pour} />
      </g>
    </g>{/if}
    {#each sugar as s (s.i)}
      {@const fall=part(p,.636+s.i*.018,.748+s.i*.018)}
      {#if fall>0 && p<.97}<path d="m-1.6 0 1.4 -1.7 2 .8 -.5 1.8 -1.6 .6Z" transform="translate({175+mix(s.x*2,s.x*17,fall)} {mix(59,113+s.y*6,fall*fall)})" fill="#fff6d8" stroke="#bdaf8f" stroke-width=".6" opacity={1-ease(p,.835+s.i*.003,.966)} />{/if}
    {/each}
  {:else if step===14}
    {@const fold=ease(p,.49,.95)}
    {@const phase=fold*4*Math.PI}
    {#each sources as group,g (group)}
      {@const t=g===0?part(p,.015,.495):part(p,.23,.76)}
      {@const mirror=g===1}
      <g transform={mirror?'translate(320 0) scale(-1 1)':undefined}>
        {#if t<1}<g transform={tipPose(Math.min(t,.81),132,62,38,61)} opacity={1-ease(t,.81,1)}>{@render colander()}</g>{/if}
        {#each group as b,j (b.i)}
          {@const wave=Math.sin(phase)*.36}
          {@const spreadX=(b.sx*Math.cos(wave)-b.sy*Math.sin(wave))*65}
          {@const spreadY=(b.sy*Math.cos(wave)+b.sx*Math.sin(wave))*13}
          {@const destX=mix(mirror?190:130,160+spreadX,fold)+b.sx*23*(1-fold)}
          {@const destY=mix(113+7*b.sy,113+spreadY,fold)}
          {@const coat=ease(t,.45+j/group.length*.36,.64+j/group.length*.29)*fold}
          <g transform={feedPose(t,132,62,38,b.sx,b.sy,j/(group.length-1),mirror?320-destX:destX,destY)}>
            <g transform="scale({mirror?-1:1} 1) rotate({b.angle*.62+wave*22}) scale(.85)">{@render morsel(b.kind,1,coat)}</g>
          </g>
        {/each}
      </g>
    {/each}
    {#if p>.45 && p<.98}
      {@const contact=ease(p,.45,.54)-ease(p,.92,.98)}
      <g opacity={contact}><WoodenSpoon x={159+45*Math.cos(phase)} y={112+9*Math.sin(phase)-7*Math.max(0,-Math.sin(phase))-24*(1-contact)} angle={23+23*Math.sin(phase)} /></g>
    {/if}
  {/if}
{/if}
