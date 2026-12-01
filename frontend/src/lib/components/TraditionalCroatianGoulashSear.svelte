<svelte:options namespace="svg" />
<script lang="ts">
  import { burner, counterBase, panToCounter } from './CarbonaraFood.svelte';
  import { pot, bubbles } from './OssobucoFood.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { oil } from './BeefBourguignonFood.svelte';
  import { panMarks } from './CarbonadaCriollaFood.svelte';
  import { bowl, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { beef, beefBit } from './TraditionalCroatianGoulashFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const turns=[1,4,9];
  const from=[[-4,-3],[7,1],[-4,3]];
  const turnTime=(index:number)=>part(p,.58+.123*index,.703+.123*index);
  const turnLift=(t:number)=>Math.sin(Math.PI*ease(t,.18,.80));
  const shot=$derived(ease(p,.018,.175));
  const px=$derived(160-68*shot);
  const py=$derived(93+21*shot);
  const size=$derived(1-.39*shot);
  const plateX=$derived(399-156*shot);
  const time=$derived(3*part(p,.19,.845));
  const srcX=(x:number)=>px+(x-160)*size;
  const srcY=(y:number)=>py+(y-93)*size;
</script>

{#snippet sear()}
  {@const fat=part(p,.015,.28)}
  {@const feed=part(p,.30,.62)}
  {@const lipY=56+18*ease(feed,.04,.24)}
  {@const fallIn=ease(feed,.24,.8)}
  {@const browned=ease(p,.53,.94)}
  {@render burner(160,177,.35+.56*ease(p,.05,.31))}{@render pot('#897561')}
  <g transform="translate(160 93)">{@render oil(ease(fat,.65,.83))}</g>{@render panMarks(browned)}
  {#if p<.285}<g transform="translate(160 93) scale(.83) translate(-160 -93)">{@render oilMeasure(fat,160,93)}</g>{/if}
  {#if p>.255}
    {@const enter=ease(p,.255,.305)}
    <g transform="translate({-170*(1-enter)} 0)">
      {#if feed<1}<g transform={tipPose(feed,147,lipY,57,71)}>{@render bowl()}</g>{/if}
      {#each beef as b,i (b)}
        {@const j=turns.indexOf(i)}
        {@const turn=j<0?0:turnTime(j)}
        {@const lift=turnLift(turn)}
        {@const crust=j<0?browned:.22*browned+.78*ease(turn,.34,.70)}
        <g transform={feedPose(feed,147,lipY,57,(b[0]-160)/81,(b[1]-93)/20,i/(beef.length-1),b[0],b[1])}>
          <g transform="translate(0 {-16*lift}) rotate({(i%3-1)*8+76*lift}) scale({b[2]*(.66+.34*fallIn)} {b[2]*(.66+.34*fallIn)*(.83-.22*lift)})">{@render beefBit(crust,1)}</g>
        </g>
      {/each}
    </g>
  {/if}
  {#each turns as i,j (i)}
    {@const t=turnTime(j)}
    {#if t>0 && t<1}
      {@const grab=ease(t,0,.18)-ease(t,.80,1)}
      <g transform="translate({beef[i][0]+2} {beef[i][1]-16*turnLift(t)-14*(1-grab)}) rotate({26*turnLift(t)}) scale(.83)" opacity={Math.min(1,grab*3)}>{@render tongs(1-grab)}</g>
    {/if}
  {/each}
  {@render bubbles(p,160,93,76,15,.53*browned)}<g transform="translate(152 81) scale(.88)">{@render steam(p,.65*browned)}</g>
{/snippet}

{#snippet remove()}
  {@const group=Math.min(2,Math.floor(time))}
  {@const f=time-group}
  {@const move=ease(f,.24,.76)}
  {@const sx=mix(srcX(160+from[group][0]),plateX+(group-1)*22,move)}
  {@const sy=mix(srcY(93+from[group][1]),122+(group%2)*5,move)-44*Math.sin(Math.PI*move)}
  <g transform="translate({px} {py}) scale({size}) translate(-160 -93)">
    {@render burner(160,177,.91*(1-ease(p,.77,.94)))}{@render pot('#897561')}<g transform="translate(160 93)">{@render oil(1-.78*part(time,0,3))}</g>{@render panMarks(1)}
  </g>
  <g transform="translate({plateX} 123) scale(.95 .85)">{@render plate()}</g>
  {#if time>0 && time<3}
    <g transform="translate({sx} {sy+4-18*(1-ease(f,0,.18))-17*ease(f,.86,1)}) rotate({-17*ease(f,.75,.93)}) scale(.96)" opacity={ease(f,0,.14)-ease(f,.90,1)}>{@render slotted()}</g>
  {/if}
  {#each beef as b,i (b)}
    {@const n=Math.min(2,Math.floor(i/3))}
    {@const load=part(time-n)}
    {@const gather=ease(load,.07,.24)}
    {@const settle=ease(load,.76,.96)}
    {@const j=i-n*3}
    {@const onSpoonX=n===2?(j%2-.5)*16:(j-1)*10}
    {@const onSpoonY=n===2?(Math.floor(j/2)-.5)*7:(j%2)*2}
    {@const gx=group===n?sx:0}
    {@const gy=group===n?sy:0}
    {@const left=plateX+(b[0]-160)*.65}
    {@const top=121+(b[1]-93)*.73}
    <g transform="translate({mix(mix(srcX(b[0]),gx+onSpoonX,gather),left,settle)} {mix(mix(srcY(b[1]),gy+onSpoonY,gather),top,settle)}) rotate({(i%3-1)*8}) scale({b[2]*mix(size,.76,settle)} {b[2]*mix(size,.76,settle)*.83})">{@render beefBit(1,1)}</g>
  {/each}
  <g transform="translate({px} {py-13}) scale({size})">{@render steam(p,.59*(1-ease(p,.77,.94)))}</g>
{/snippet}

{#snippet moreOil()}
  {@const move=ease(p,.025,.32)}
  {@const fill=part(p,.36,.95)}
  <g transform="translate(14 0)">
    {@render counterBase(move,0)}
    <g transform={panToCounter(move)}><g transform="translate({-14+146*move} {-13*Math.sin(Math.PI*move)})">
      {@render pot('#897561')}<g transform="translate(160 93)">{@render oil(.22+.78*ease(fill,.65,.83))}</g>{@render panMarks(1)}
      {#if p>.34 && p<.96}<g transform="translate(160 93) scale(.87) translate(-160 -93)" opacity={ease(p,.34,.38)}>{@render oilMeasure(fill,160,93)}</g>{/if}
    </g></g>
  </g>
{/snippet}
{#if step===5}{@render sear()}{:else if step===6}{@render remove()}{:else if step===7}{@render moreOil()}{/if}
