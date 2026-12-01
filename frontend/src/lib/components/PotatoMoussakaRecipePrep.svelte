<svelte:options namespace="svg" />

<script lang="ts">
  import PotatoPeel from './PierogiFilling.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import { potato } from './PierogiFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { carrotDie } from './PoultryHeartGoulashFood.svelte';
  import CrushClove from './ChiliConCarnePrep.svelte';
  import ChefKnife from './ChefKnife.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import { basin, colander } from './LazankiWithSauerkrautAndSausageFood.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { garlic } from './FalafelPitaFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const columns = Array.from({length: 10}, (_, i) => i);
  const potatoRows = [78, 90, 102, 114, 126, 138];
  const carrotRows = [97, 109, 121];
  // Width of the flesh in each row, so the tapered ends make smaller dice.
  const potatoSpans = [[103,185],[94,195],[90,199],[90,199],[95,194],[104,184]];
  const carrotSpans = [[154,223],[85,225],[173,221]];
  const cubes = sites(26).sort((a,b)=>a.y-b.y);
</script>

{#snippet dice(root: 'potato' | 'carrot', t: number)}
  {@const orange = root === 'carrot'}
  {@const rows = orange ? carrotRows : potatoRows}
  {@const left = orange ? 83 : 87}
  {@const width = orange ? 14.5 : 11.5}
  {@const right = left + columns.length * width}
  {@const slit = (rows.length-1) * part(t,.02,.37)}
  {@const cross = 9 * part(t,.40,.94)}
  {@const base = `${id}-${root}`}
  {@render board()}
  <defs>
    <g id="{base}-root">
      {#if orange}<g transform="translate(85 115)">{@render carrot()}</g>
      {:else}<g transform="translate(144 115) scale(1.55)">{@render potato()}</g>{/if}
    </g>
  </defs>
  {#if slit===0}<use href="#{base}-root" />{/if}
  {#each rows as y,r (y)}
    {@const cutAbove = Math.min(r,Math.floor(slit))}
    {@const dy = 1.8*(cutAbove+(cutAbove<r?ease(slit-cutAbove,.70,.97):0))}
    {@const span = (orange?carrotSpans:potatoSpans)[r]}
    {@const contact = .06+.62*(y+12+dy-58)/104}
    {@const k = Math.min(8,Math.floor(cross))}
    {@const count = k + Number(cross-k >= contact)}
    {#if slit>0 && count<9}
      <clipPath id="{base}-strip{r}"><rect x={left+count*width} {y} width={(10-count)*width} height="12" /></clipPath>
      <g transform="translate(0 {dy})"><use href="#{base}-root" clip-path="url(#{base}-strip{r})" /></g>
    {/if}
    {#each columns as c (c)}
      {#if c<count || count===9}
        {@const released = ease(cross,Math.min(c,8)+contact,Math.min(c,8)+contact+.22)}
        {@const x = left+c*width}
        {@const lo = Math.max(x,span[0])}
        {@const hi = Math.min(x+width,span[1])}
        <g transform="translate({(c-8)*3.1*released} {dy+((c+r)%3-1)*1.6*released})">
          {#if released<1}
            <clipPath id="{base}-piece{r}-{c}"><rect {x} {y} {width} height="12" /></clipPath>
            <use href="#{base}-root" clip-path="url(#{base}-piece{r}-{c})" opacity={1-released} />
          {/if}
          {#if released>0 && hi>lo}
            <g transform="translate({(lo+hi)/2} {y+6}) rotate({((c+2*r)%5-2)*5*released}) scale({Math.sqrt((hi-lo)/width)*width/(orange?12.5:24)})" opacity={released}>
              {#if orange}{@render carrotDie()}{:else}{@render potatoCube()}{/if}
            </g>
          {/if}
        </g>
      {/if}
    {/each}
  {/each}
  {#if t<.39 && (!orange || t>0)}
    {@const r = Math.min(rows.length-2,Math.floor(slit))}
    {@const f = slit-r}
    {@const reset = ease(f,.76,1)}
    <g opacity={1-ease(t,.37,.39)}><ChefKnife transform="translate({mix(left,right,ease(f,.06,.70)-reset)} {rows[r+1]+1.8*r-18*(1-ease(f,0,.06)+Math.sin(Math.PI*reset)) + 13.8*reset}) scale(-.55 .55) translate(48 22)" /></g>
  {:else if t>=.39 && t<.99}
    {@const k = Math.min(8,Math.floor(cross))}
    {@const f = cross-k}
    {@const down = part(f,.06,.68)-ease(f,.72,.90)}
    <g opacity={ease(t,.39,.40)-ease(t,.94,.99)}>
      <ChefKnife transform="translate({left+width*(k+1+ease(f,.90,1))} {58+104*down}) rotate(-90) scale(.61) translate(48 22)" />
    </g>
  {/if}
{/snippet}

{#if step === 2}
  <PotatoPeel step={1} progress={p} />
{:else if step === 3}
  {@render dice('potato',p)}
{:else if step === 4}
  {@const jet = ease(p,.04,.13)-ease(p,.54,.63)}
  {@const drain = ease(p,.59,.78)}
  {@const lift = Math.sin(Math.PI*drain)*12}
  {@const x = 138+49*drain+10*Math.sin(2*Math.PI*part(p,.12,.55))}
  {@const y = 116-5*drain-lift}
  {@render basin()}
  <g transform="translate({x} {y}) scale(1.23 1.08)">
    {@render colander()}
    {#each cubes as c (c.i)}<g transform="translate({51*c.x} {9*c.y-4*(1-c.x*c.x)}) rotate({c.angle*.37}) scale(.51)">{@render potatoCube()}</g>{/each}
  </g>
  {@render shower(138,40,59,jet)}
  {#each [-38,-19,4,22,39] as dx,i (dx)}
    {@const f = (p*5+i*.21)%1}
    <path d="M0 -3q-4 5-1 6q4 1 1-6Z" transform="translate({x+dx} {y+42+f*f*19})" opacity={(ease(p,.12,.22)-ease(p,.82+i*.01,.94+i*.01))*Math.sin(Math.PI*f)} stroke="#6794a1" stroke-width=".7" fill="#a6d9df" />
  {/each}
{:else if step === 5}
  <g transform="translate(-5 -3) scale(.80 .76)">{@render dice('carrot',part(p,.41,.99))}</g>
  <g transform="translate(78 72) scale(.72 .69)"><OnionPrep action="dice" progress={part(p,0,.39)} /></g>
{:else if step === 6}
  {@const peel = ease(p,.07,.29)}
  {@const carry = ease(p,.33,.46)}
  {#if p<.46}
    <g opacity={1-carry}>{@render board()}</g>
    <g transform="translate({mix(149,91,carry)} {mix(128,55,carry)-12*Math.sin(Math.PI*carry)}) rotate({-14*carry}) scale({mix(1.53,.52,carry)})">
      {@render garlic()}
    </g>
    <g opacity={1-carry} transform="translate(149 128) scale(1.53)">
      <g transform="translate({-21*peel} {-18*Math.sin(Math.PI*peel)+7*peel}) rotate({-45*peel})">
        <path d="M12 -22Q0 -18-12 -7Q-24 1-16 9Q-10 14-1 9Q-7 -1 3 -12Z" fill="#caa78f" stroke="#96745e" stroke-width="1.3" />
        <path d="M-15 6q1-10 13-16" fill="none" stroke="#f1d5bc" stroke-width="1" />
      </g>
      <g transform="translate({25*peel} {-19*Math.sin(Math.PI*peel)+5*peel}) rotate({55*peel})">
        <path d="M12 -22Q27 -19 20 -4Q14 13-2 12Q-10 5 0 -7Z" fill="#ddc0ab" stroke="#a68971" stroke-width="1.2" />
        <path d="M6 4q8-7 10-17" fill="none" stroke="#f2d9c3" stroke-width="1.2" />
      </g>
    </g>
    {#if p<.34}<g opacity={1-ease(p,.29,.34)}><ChefKnife transform="translate({153+24*peel} {102-16*(1-ease(p,.01,.07))-21*peel}) rotate(-39) scale(.58) translate(48 22)" /></g>{/if}
  {:else}
    <CrushClove step={6} progress={part(p,.46,1)} />
  {/if}
{/if}
