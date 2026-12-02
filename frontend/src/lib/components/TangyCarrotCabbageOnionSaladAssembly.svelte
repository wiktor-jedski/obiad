<svelte:options namespace="svg" />
<script lang="ts">
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { stream } from './CarbonaraFood.svelte';
  import { feedPose, tipPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { vegetables, pepper, herbs, nuts, ingredient, largeBowl, dressing, clusterX, pileY, type Piece } from './TangyCarrotCabbageOnionSaladFood.svelte';

  let {step, progress: p}: {step: number; progress: number} = $props();
  const cx = 160, cy = 133;
  const lip = (q: number) => 107 + 16*(1-ease(q,.035,.23)) + 103*part(q,.22,.72);
  const release = (b: Piece) => .23+.46*b.order;
  function layout(b: Piece) {
    const herb = b.kind==='mint' || b.kind==='coriander';
    const startX = b.kind==='chilli' ? lip(release(b))+5-cx : clusterX(b)+b.x*27;
    const startY = b.kind==='chilli' ? -7+5*b.y : pileY(b.x,b.y);
    const mixedX = herb ? (b.kind==='mint'?-31:31)+b.x*26 : 72*b.x;
    const mixedY = pileY(b.x,b.y)-(herb?3:0);
    const endX = -72*b.x, endY = pileY(-b.x,b.y)-(b.kind==='peanut'?4:0);
    return {b, startX, startY, mixedX, mixedY, endX, endY, a0: b.angle*.67, a1: b.angle+(b.i%2?13:-12), a2: -b.angle+(b.i%2?-18:21)};
  }
  type Item = ReturnType<typeof layout>;
  const roots = vegetables.map(layout), chilli = pepper.map(layout), leaves = herbs.map(layout), peanuts = nuts.map(layout);
  const slaw = [...roots,...chilli], greenSlaw = [...slaw,...leaves], servedSlaw = [...greenSlaw,...peanuts];
</script>

{#snippet tippingPlate(q: number, x: number, y: number, rim: number)}
  {#if q<1}
    {@const away = ease(q,.81,1)}
    <g transform="translate(0 {-5*away}) {tipPose(Math.min(q,.81),x,y,rim,86)}" opacity={1-away}>{@render plate()}</g>
  {/if}
{/snippet}

{#snippet toss(items: Item[], clock: number, second: boolean)}
  {#each items as item (item.b.key)}
    {@const b = item.b}
    {@const x0 = second ? item.mixedX : item.startX}
    {@const y0 = second ? item.mixedY : item.startY}
    {@const side = x0<0 ? -1 : 1}
    {@const f = part(clock-(side===1?1:0))}
    {@const travel = ease(f,.23,.72)}
    {@const grip = ease(f,.12,.24)-ease(f,.70,.87)}
    {@const jaw = side*mix(39,-23,travel)}
    {@const x = mix(mix(x0,second?item.endX:item.mixedX,travel),jaw+b.x*12,.86*grip)}
    {@const y = mix(mix(y0,second?item.endY:item.mixedY,travel),-7+5*b.y,grip)-(36+3*b.y)*Math.sin(travel*Math.PI)}
    <g transform="translate({cx+x} {cy+y}) rotate({mix(second?item.a1:item.a0,second?item.a2:item.a1,travel)+side*19*Math.sin(travel*Math.PI)})">{@render ingredient(b,1)}</g>
  {/each}
  {#if clock>0 && clock<2}
    {@const k = Math.floor(clock)}
    {@const f = clock-k}
    {@const travel = ease(f,.23,.72)}
    {@const touch = ease(f,.01,.13)-ease(f,.84,1)}
    {@const grip = ease(f,.12,.24)-ease(f,.70,.87)}
    <g transform="translate({cx+(k?1:-1)*mix(39,-23,travel)} {cy-7-36*Math.sin(travel*Math.PI)-24*(1-touch)}) rotate({(k?1:-1)*11*Math.sin(travel*Math.PI)}) scale(.83)" opacity={touch}>{@render tongs(1-grip)}</g>
  {/if}
{/snippet}

{#if step===3}
  {@const q = part(p,.03,.95)}
  <g transform="translate({cx} {cy})">{@render largeBowl()}</g>
  {@render tippingPlate(q,167,94,71)}
  {#each roots as item (item.b.key)}
    {@const b = item.b}
    {@const group = b.kind==='carrot'?0:b.kind==='cabbage'?1:2}
    {@const order = (group+b.order*.92)/3}
    {@const drop = ease(q,.24+.36*order,.43+.36*order)}
    <g transform="{feedPose(q,167,94,71,.65-.65*group+.26*b.x,.61*b.y,order,cx+item.startX,cy+item.startY)} rotate({item.a0+30*ease(q,.04,.24)*(1-drop)}) scale({mix(.78,1,drop)})">{@render ingredient(b)}</g>
  {/each}
{:else if step===8}
  {@const q = part(p,.02,.44)}
  {@const fold = 2*part(p,.44,.965)}
  {@const tilt = 35*ease(q,.035,.23)}
  {@const away = ease(q,.77,1)}
  <g transform="translate({cx} {cy})">{@render largeBowl()}</g>
  {#if q<1}
    {#each roots as item (item.b.key)}
      {@const at = .27+.45*part(item.startX,-56,56)}
      <g transform="translate({cx+item.startX} {cy+item.startY}) rotate({item.a0})">{@render ingredient(item.b,ease(q,at,at+.08))}</g>
    {/each}
    <g transform="translate({lip(q)+12*away} {70-3*away}) rotate({tilt-12*away}) translate(-56.8 0)" opacity={1-away}>
      {@render dressing(1-ease(q,.21,.76),1,1)}
    </g>
    {@const hitX = lip(q-.052)+5}
    {@const hitY = cy-9+3*Math.sin(q*24)}
    {@render stream(`M${lip(q)} 70 Q${lip(q)+4} 87 ${hitX} ${hitY}`,.209,.777,q,'#ceae61',4.4)}
    {#each chilli as item (item.b.key)}
      {@const b = item.b}
      {@const at = release(b)}
      {@const slide = ease(q,at-.14,at)}
      {@const drop = part(q,at,at+.074)}
      {@const a = tilt*Math.PI/180}
      {@const dx = (-56.8+b.x*39)*(1-slide)}
      {@const dy = 7.5*b.y*(1-slide)}
      {@const px = lip(Math.min(q,at))+dx*Math.cos(a)-dy*Math.sin(a)}
      {@const py = 70+dx*Math.sin(a)+dy*Math.cos(a)}
      <g transform="translate({mix(px,cx+item.startX,drop)} {mix(py,cy+item.startY,drop*drop)}) rotate({mix(b.angle+60+tilt,item.a0,drop)})">{@render ingredient(b)}</g>
    {/each}
  {:else}{@render toss(slaw,fold,false)}{/if}
  {#if q>.26 && fold<.7}
    <path d="M112 125q6 -4 13 -1t12 -1q6 -4 13 -1t12 -1q6 -4 13 -1t12 -1q6 -4 13 -1t11 -1" pathLength="1" stroke-dasharray="{part(q,.26,.775)} 2" stroke="#e7c879" stroke-width="2.3" fill="none" opacity={.88*(1-ease(fold,0,.7))}/>
  {/if}
{:else if step===9}
  {@const q = part(p,.015,.42)}
  {@const fold = 2*part(p,.42,.965)}
  <g transform="translate({cx} {cy})">{@render largeBowl()}</g>
  {#if q<1}
    {#each slaw as item (item.b.key)}<g transform="translate({cx+item.mixedX} {cy+item.mixedY}) rotate({item.a1})">{@render ingredient(item.b,1)}</g>{/each}
    {@render tippingPlate(q,169,72,48)}
    {#each leaves as item (item.b.key)}
      {@const b = item.b}
      {@const mint = b.kind==='mint'}
      {@const order = ((mint?0:1)+b.order*.93)/2}
      {@const drop = ease(q,.24+.36*order,.43+.36*order)}
      <g transform="{feedPose(q,169,72,48,(mint?.43:-.43)+.40*b.x,.62*b.y,order,cx+item.mixedX,cy+item.mixedY)} rotate({mix(b.angle,item.a1,drop)+40*Math.sin(drop*Math.PI)})">{@render ingredient(b)}</g>
    {/each}
  {:else}{@render toss(greenSlaw,fold,true)}{/if}
{:else if step===11}
  {@const shower = part(p,.015,.37)}
  {@const frame = ease(p,.37,.53)}
  {@const gather = ease(p,.545,.61)-ease(p,.815,.885)}
  {@const carry = ease(p,.61,.815)}
  {@const hero = ease(p,.89,.985)}
  {@const bx = mix(cx,77,frame)-183*hero}
  {@const by = mix(cy,108,frame)}
  {@const bs = mix(1,.70,frame)}
  {@const px = mix(418,228,frame)-68*hero}
  {@const py = mix(147,131,hero)}
  {@const ps = .91+.49*hero}
  <g transform="translate({bx} {by}) scale({bs})">{@render largeBowl()}</g>
  {#if frame>0}<g transform="translate({px} {py}) scale({ps})">{@render plate()}</g>{/if}
  {@render tippingPlate(shower,158,66,33)}
  {#each servedSlaw as item (item.b.key)}
    {@const b = item.b}
    {@const chosen = item.endX>=0}
    {@const move = chosen?carry:0}
    {@const grip = chosen?gather:0}
    {@const x = mix(bx+bs*35,px,move)+(item.endX-35)*mix(bs,1.63*ps,move)*(1-.87*grip)}
    {@const y = mix(by,py-2,move)+item.endY*mix(bs,ps,move)*(1-.68*grip)-37*Math.sin(move*Math.PI)}
    {#if b.kind==='peanut' && shower<1}
      <g transform="{feedPose(shower,158,66,33,b.x,b.y,b.order,x,y)} rotate({item.a2+90*ease(shower,.24+.36*b.order,.43+.36*b.order)})">{@render ingredient(b)}</g>
    {:else}
      <g transform="translate({x} {y}) rotate({item.a2+(b.kind==='peanut'?90:0)+13*Math.sin(move*Math.PI)}) scale({mix(bs,ps,move)})">{@render ingredient(b,1)}</g>
    {/if}
  {/each}
  {#if p>.53 && p<.90}
    {@const contact = ease(p,.53,.55)-ease(p,.87,.90)}
    <g transform="translate({mix(bx+bs*35,px,carry)} {mix(by,py-2,carry)-5-37*Math.sin(Math.PI*carry)-27*(1-contact)}) rotate({8+11*Math.sin(Math.PI*carry)}) scale(.78)" opacity={contact}>{@render tongs(1-gather)}</g>
  {/if}
{/if}
