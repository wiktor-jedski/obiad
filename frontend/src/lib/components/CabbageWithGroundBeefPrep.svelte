<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import PepperPrep from './ChiliConCarnePepper.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const id = $props.id();
  const cols = [86, 108, 128, 148, 168, 188, 208, 235];
  const stations = [0, 1, 2];
  const rootRows = [78, 100, 120, 139, 158];
  const leafRows = [67, 100, 122, 160];
  const rootTops = rootRows.slice(0,-1);
  const leafTops = leafRows.slice(0,-1);
  const cutCols = cols.slice(0, -1);
  function separation(clock: number, col: number, contact: number) {
    const age = Math.max(0, Math.min(6-col, clock-col-contact));
    const n = Math.floor(age);
    return -5 * (n + ease(age-n, 0, .20));
  }
</script>

{#snippet cabbageHalf()}
  <g transform="translate(161 117)">
    <path d="M-67 3 Q-72 -18 -52 -32 Q-39 -47 -17 -45 Q5 -53 24 -42 Q51 -40 62 -22 Q75 -6 65 15 Q55 34 29 38 Q2 49 -24 38 Q-57 34 -67 3Z" fill="#8fa873" stroke="#627848" />
    <path d="M-64 -1 Q-65 -19 -45 -32 Q-28 -44 -8 -40 Q9 -48 29 -36 Q50 -35 60 -17 Q69 -4 57 13 Q40 30 20 30 Q1 42 -22 30 Q-52 27 -64 -1Z" fill="#e2e8b3" stroke="#b6c693" />
    {#each [1,.82,.64,.44] as size (size)}
      <g transform="translate(0 11) scale({size}) translate(0 -11)" fill="none">
        <path d="M-4 30 C-22 18 -38 24 -49 5 C-55 -4 -49 -13 -58 -16 M-50 -9 Q-52 -24 -34 -27 Q-22 -39 -9 -32 Q-1 -37 8 -33 M5 26 Q21 15 36 16 Q51 10 54 -4 Q49 -13 56 -17 M42 -15 Q38 -26 22 -23 Q17 -34 4 -29" stroke="#a7bb87" stroke-width="2.7" />
        <path d="M-9 24 Q-20 11 -29 12 T-45 -9 M8 18 Q12 11 22 9 T36 -9 M-20 -24 Q-16 -28 -11 -25" stroke="#fff1c8" stroke-width="3" />
      </g>
    {/each}
    <path d="M-12 30 Q-6 18 -3 2 Q1 -6 3 2 Q7 18 15 29 Q3 37 -12 30Z" fill="#f2edc8" stroke="#c2c69a" stroke-width="1.3" />
  </g>
{/snippet}

{#snippet chop(t: number, cabbage: boolean)}
  {@const rows = cabbage ? leafRows : rootRows}
  {@const prefix = `${id}-${cabbage ? 'leaf' : 'root'}`}
  {@const lengthwise = part(t,.015,.32)*2}
  {@const cross = part(t,.34,.96)*6}
  {@const k = Math.min(5,Math.floor(cross))}
  {@const f = cross-k}
  {@const raised = cabbage ? 66 : 78}
  {@const lowered = cabbage ? 167 : 160}
  {@render board()}
  <g transform={cabbage ? 'translate(16 19) scale(.9)' : undefined}>
  <defs>
    <g id="{prefix}-food">
      {#if cabbage}{@render cabbageHalf()}
      {:else}{#each [100,139] as y (y)}<g transform="translate(90 {y})">{@render carrot()}</g>{/each}{/if}
    </g>
  </defs>
  {#each (cabbage ? leafTops : rootTops) as top,r (top)}
    {@const bottom = rows[r+1]}
    {@const firstCut = ease(lengthwise,.76,.96)}
    {@const secondCut = ease(lengthwise,1.76,1.96)}
    {@const dy = cabbage ? (r===0 ? -3*firstCut : 3*firstCut+(r===1?-3:3)*secondCut) : (r%2===0 ? -4 : 2)*(r<2?firstCut:secondCut)}
    {@const contact = .045+.62*(bottom+dy-raised)/(lowered-raised)}
    {@const done = k+Number(f>=contact)}
    {#if done<6}
      <clipPath id="{prefix}-remain{r}"><rect x={cols[done]} y={top} width={235-cols[done]} height={bottom-top} /></clipPath>
      <g transform="translate(0 {dy})"><g clip-path="url(#{prefix}-remain{r})"><use href="#{prefix}-food" /></g></g>
    {/if}
    {#each cutCols as left,c (left)}
      {#if c<done || done===6}
        {@const dx = c===6 ? 4*ease(cross,5+contact,5+contact+.2) : separation(cross,c,contact)}
        {@const released = ease(cross,Math.min(c,5)+contact,Math.min(c,5)+contact+.29)}
        {@const stagger = (r-(cabbage?1:1.5))*7+((19*c+7*r)%11)-5}
        {@const nudge = ((7*c+3*r)%15)-7+(r===0?6:r===rows.length-2?-4:0)}
        {@const angle = ((31*c+47*r)%83)-41}
        <clipPath id="{prefix}-piece{r}-{c}"><rect x={left} y={top} width={cols[c+1]-left} height={bottom-top} /></clipPath>
        <g transform="translate({dx+stagger*released} {dy+nudge*released}) rotate({angle*released} {(left+cols[c+1])/2} {(top+bottom)/2})"><g clip-path="url(#{prefix}-piece{r}-{c})"><use href="#{prefix}-food" /></g></g>
      {/if}
    {/each}
  {/each}
  {#if t<.34}
    {@const row = Math.min(1,Math.floor(lengthwise))}
    {@const phase = lengthwise-row}
    {@const sweep = ease(phase,.07,.76)}
    {@const up = (1-ease(phase,0,.07))+ease(phase,.77,.94)}
    <g opacity={1-ease(phase,.85,1)}><ChefKnife transform="translate({89+145*sweep} {100+row*(cabbage ? 25 : 39)-19*up}) scale(-.59 .59) translate(48 22)" /></g>
  {:else if t<.99}
    {@const down = part(f,.045,.665)-ease(f,.72,.90)}
    <g opacity={ease(t,.34,.35)-ease(t,.96,.99)}><ChefKnife transform="translate({mix(cols[k+1],cols[Math.min(6,k+2)],ease(f,.90,1))} {mix(raised,lowered,down)}) rotate(-104) scale(.48) translate(48 22)" /></g>
  {/if}
  </g>
{/snippet}

{#if step===3}
  {@render chop(p,true)}
{:else}
  <!-- Pull from a three-board overview into each cut; return to all three chopped vegetables. -->
  {@const focus = ease(p,0,.055)-ease(p,.945,1)}
  {@const shift = ease(p,.297,.362)+ease(p,.61,.677)}
  {@const zoom = 1+1.1*focus}
  {@const targetX = shift<=1 ? mix(80,240,shift) : mix(240,160,shift-1)}
  {@const targetY = mix(52,142,Math.max(0,shift-1))-7}
  <g transform="translate(160 100) scale({zoom}) translate({-mix(160,targetX,focus)} {-mix(100,targetY,focus)})">
    {#each stations as s (s)}
      <g transform="translate({s===0?80:s===1?240:160} {s===2?142:52}) scale(.50) translate(-160 -116)">
        {#if s===0}<OnionPrep action="dice" progress={part(p,.035,.295)} />
        {:else if s===1}{@render chop(part(p,.358,.610),false)}
        {:else}<PepperPrep progress={part(p,.658,.954)} />{/if}
      </g>
    {/each}
  </g>
{/if}
