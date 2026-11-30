<svelte:options namespace="svg" />

<script lang="ts">
  import { spoon, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { burner, fat } from './CarbonaraFood.svelte';
  import { oilBottle, cover, steam } from './ChickenCouscousTools.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { timer } from './PadThai.svelte';
  import { bubbles, skilletPour, stream } from './OssobucoFood.svelte';
  import { batch, strip, butter, fond, beefBowl, seasoning } from './BeefStroganoffFood.svelte';
  import Skillet from './Skillet.svelte';
  let {step, progress: p}: {step: number; progress: number} = $props();
  const groups = [0,1,2];
  const juices = '#895338';
  const bx = 240, by = 138;
  function rawY(i: number) { return 43+i*2.9; }
  function panX(i: number) { return 99+batch[i][0]*1.17; }
  function panY(i: number) { return 125+batch[i][1]*1.06; }
  function storedX(b: number,i: number) { return bx+.78*(batch[i][0]+(b-1)*3); }
  function storedY(b: number,i: number) { return by+.78*(batch[i][1]*(.71-b*.08)-4-b*4); }
  // The tongs carry one close bundle; strips spread only after the bundle reaches the skillet.
  function incoming(b: number, i: number, t: number) {
    const carry = ease(t,.15,.68), spread = ease(t,.68,.97);
    const x = mix(237+(b-1)*29,99,carry), y = mix(50,125,carry)-16*Math.sin(carry*Math.PI);
    return {
      x: mix(x+batch[i][0]*.2,panX(i),spread), y: mix(y+rawY(i)-50,panY(i),spread),
      angle:mix(-8+i*2,batch[i][2],spread), size:mix(.56,.73,spread)
    };
  }
  // The first batch is already seared. Each later batch enters only after its predecessor leaves.
  const starts = [0,.24,.62];
  const ends = [.24,.62,1];
  function batchPose(b: number,i: number) {
    const t = part(p,starts[b],ends[b]), at = incoming(b,i,b?part(t,0,.29):1);
    const brown = b ? ease(t,.31,.535) : 1;
    const gather = b ? ease(t,.54,.67) : ease(t,.11,.39);
    const carry = b ? ease(t,.67,.91) : ease(t,.39,.82);
    const release = b ? ease(t,.87,.99) : ease(t,.78,.97);
    const cx = mix(99,bx,carry), cy = mix(125,by-17,carry)-Math.sin(carry*Math.PI)*46;
    const x = mix(at.x,cx+batch[i][0]*.22,gather), y = mix(at.y,cy+batch[i][1]*.32,gather);
    return {x:mix(x,storedX(b,i),release),y:mix(y,storedY(b,i),release), angle:mix(at.angle,batch[i][2]+b*13,release), size:mix(at.size,.62,release), brown};
  }
</script>

{#snippet fats(first: boolean)}
  {@const t = first ? part(p,.5,.98) : part(p,.05,.97)}
  {@const oil = ease(p,.3,.43)}
  {@const lower = ease(t,.04,.32)}
  {@const fall = ease(t,.31,.48)}
  {@const melt = ease(t,.5,.95)}
  {@const leave = ease(t,.44,.74)}
  {@const amount = first ? .54*(oil+melt) : 1.04*melt}
  {@render burner(146,174,first?.25+.75*ease(p,0,.2):.57)}
  <Skillet metalHandle />
  {#if !first}{@render fond()}{/if}
  {@render fat(amount,.25)}
  {#if first && p<.5}
    {@const tip = ease(p,.23,.32)}
    {@const retreat = ease(p,.42,.5)}
    {@const level = ease(p,.045,.2)*(1-oil)}
    {@render stream(142,91,146,120,'#dbc268',3.3,ease(p,.29,.33)-ease(p,.39,.43))}
    <g transform="translate({150-38*retreat} {83-22*retreat}) rotate({-43*tip}) scale(-.84 .84)" opacity={1-retreat}>
      {@render spoon()}
      {#if level>0}<ellipse rx={12*Math.sqrt(level)} ry={5.8*Math.sqrt(level)} transform="rotate(-21)" fill="#dac16a" stroke="none" />{/if}
    </g>
    <g transform="translate(39 -1) scale(.7)">{@render oilBottle(p)}</g>
  {/if}
  {#if !first || p>.5}
    {#if leave<1}<g transform="translate({mix(218,170,lower)+64*leave} {mix(62,89,lower)-54*leave}) rotate({-14-36*fall}) scale(.9)">{@render spoon()}</g>{/if}
    {#if melt<1}<g transform="translate({mix(mix(218,170,lower),157,fall)} {mix(mix(59,86,lower),117,fall)-Math.sin(fall*Math.PI)*3}) rotate({-9+11*fall}) scale({.83*(1-melt)})">{@render butter()}</g>{/if}
  {/if}
  {#if amount>.25}{@render bubbles(p,146,120,56,10,.5*melt)}{/if}
{/snippet}
{#snippet station(juice: number)}
  {@render burner(100,164,1)}
  <g transform="translate(100 125) scale(.71) translate(-146 -120)">
    <Skillet metalHandle />{@render fat(1.05,1)}
    {#if juice>0}<ellipse cx="147" cy="122" rx={78*juice} ry={19*juice} fill={juices} stroke="none" opacity=".8" />{/if}
    {@render bubbles(p,146,120,65,21,.58)}
  </g>
{/snippet}
{#snippet rawTongs(b: number,t: number)}
  {@const carry = ease(t,.15,.68)}
  {@const grip = ease(t,0,.15)-ease(t,.68,.88)}
  {@const lift = ease(t,.85,1)}
  <g transform="translate({mix(237+(b-1)*29,99,carry)} {mix(50,125,carry)-16*Math.sin(carry*Math.PI)-6*(1-grip)-14*lift}) scale(.67)" opacity={1-lift}>{@render tongs(1-grip)}</g>
{/snippet}
{#snippet firstBatch()}
  {@const cook = part(p,.37,.93)}
  {@render station(.58*cook)}
  <g transform="translate(235 54) scale(.91 .86)">{@render plate()}</g>
  {#each groups as b (b)}{#each batch as s,i (s)}
    {@const at = incoming(b,i,b===0?part(p,0,.37):0)}
    {@const brown = b===0?ease(cook,i*.035,.8+i*.035):0}
    <g transform="translate({at.x} {at.y}) rotate({at.angle}) scale({at.size})">{@render strip(brown)}</g>
  {/each}{/each}
  {#if p<.37}{@render rawTongs(0,part(p,0,.37))}{/if}
  <g transform="translate(6 3) scale(.84)">{@render timer('≈2 min',cook)}</g>
{/snippet}
{#snippet batches()}
  {@const b = p<starts[1]?0:p<starts[2]?1:2}
  {@const t = part(p,starts[b],ends[b])}
  {@const enter = b?ease(t,.47,.59):ease(t,0,.19)}
  {@const carry = b?ease(t,.67,.91):ease(t,.39,.82)}
  {@const tip = b?ease(t,.85,.98):ease(t,.76,.93)}
  {@const reset = b?ease(t,.94,1):ease(t,.9,1)}
  {@const sx = mix(99,bx,carry)}
  {@const sy = mix(125,by-17,carry)-Math.sin(carry*Math.PI)*46}
  {@render station(.58+.42*p)}
  <g transform="translate(235 54) scale(.91 .86)">{@render plate()}</g>
  <g transform="translate({bx} {by}) scale(.78)">{@render bowl()}</g>
  {#if b>0 && t<.29}{@render rawTongs(b,part(t,0,.29))}{/if}
  {#if enter>0 && reset<1}
    <g transform="translate({sx+14*(1-enter)+18*reset} {sy-32*(1-enter)-22*reset+5}) rotate({6-19*tip}) scale(-1 .99)" opacity={enter*(1-reset)}>{@render slotted()}</g>
  {/if}
  {#each groups as g (g)}{#each batch as s,i (s)}
    {@const at=batchPose(g,i)}
    <g transform="translate({at.x} {at.y}) rotate({at.angle}) scale({at.size})">{@render strip(at.brown)}</g>
  {/each}{/each}
  {#if b>0 && t>.29 && t<.57}<g transform="translate(6 3) scale(.84)">{@render timer('≈2 min',part(t,.29,.55))}</g>{/if}
{/snippet}
{#snippet juicesOver()}
  {@const add = ease(p,.27,.79)}
  <g transform="translate(160 135) scale(1.18)">{@render beefBowl(add)}</g>
  {@render skilletPour(p,146,69,150,128,juices)}
  {#if p>.3 && p<.85}<ellipse cx="150" cy="128" rx={2+8*add} ry={1+2*add} fill="#9b6b46" stroke="none" />{/if}
{/snippet}
{#snippet keepWarm()}
  <g transform="translate(160 135) scale(1.18)">{@render beefBowl(1,ease(p,.08,.53))}</g>
  <g opacity={1-ease(p,.51,.85)}>{@render steam(170,105,p)}</g>
  {@render seasoning(part(p,0,.55),136,180,120)}
  <g transform="translate(160 135) scale(.89 .71) translate(-146 -120)">{@render cover(1-ease(p,.54,.96),.36*ease(p,.8,1))}</g>
{/snippet}

{#if step===9}{@render fats(true)}
{:else if step===10}{@render firstBatch()}
{:else if step===11}{@render batches()}
{:else if step===12}{@render juicesOver()}
{:else if step===13}{@render keepWarm()}
{:else if step===14}{@render fats(false)}{/if}
