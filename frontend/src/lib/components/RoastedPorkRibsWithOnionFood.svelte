<svelte:options namespace="svg" />

<script module lang="ts">
  import { strip } from './MejadraKitchen.svelte';
  import { pot, lid } from './OssobucoFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { ease, mix } from './ZucchiniKitchen.svelte';
  export { rack, portion, roaster, onions, cover, gloss };
  export const sections = [0, 1, 2, 3];
  const bones = Array.from({ length: 12 }, (_, i) => i);
  const boneTip = 'M-4 -14 Q-4 -22 -1 -26 Q1 -30 5 -28 Q8 -29 9 -26 Q9 -23 6 -21 L4 -13Z';
  const grain = Array.from({ length: 13 }, (_, i) => [5 + i * 19 % 40, -8 + i * 7 % 21]);
  const arcs = [[-53,-10,-15],[-26,-14,8],[5,-15,-24],[36,-11,28],[59,-6,-3],[-59,2,14],[-29,0,-12],[2,-2,25],[31,2,12],[51,6,-14],[-46,12,-2],[-17,14,30],[11,12,-15],[35,14,5]];
  function outline(n: number, front: boolean) {
    const w = 48*n;
    if (front) return `M0 8 ${'q8 4 16 3 q7 5 16 1 q7 3 16 -4 '.repeat(n)} v6 ${'q-8 7 -16 3 q-10 4 -16 -2 q-8 2 -16 -1 '.repeat(n)} Z`;
    return `M0 8 Q-1 -2 5 -16 ${'q6 -4 13 -2 q8 -4 17 0 q8 -4 18 2 '.repeat(n)} Q${w+5} -4 ${w} 8 ${'q-8 7 -16 4 q-9 4 -16 -1 q-9 1 -16 -3 '.repeat(n)}Z`;
  }
  const top = [outline(1,false), outline(4,false)];
  const flank = [outline(1,true), outline(4,true)];
</script>

<!-- Parallel, curved bones continue underneath a single marbled rack. -->
{#snippet rack(n: 1 | 4, brown = 0, underside = false, seasoning = 0, roast = 0)}
  {@const color = `hsl(${9+14*brown} ${48+3*brown}% ${65-29*brown-5*roast}%)`}
  {@const surface = top[n === 1 ? 0 : 1]}
  <g stroke="#6e473a" stroke-width="1.35" stroke-linejoin="round">
    {#each bones.slice(0,n*3) as i (i)}
      <g transform="translate({8+i*16} {-3.5*roast}) rotate({(i%3-1)*3})">
        <path d={boneTip} fill={brown > .55 ? '#e5cda2' : '#f5ddc1'} stroke="#aa886d" />
        <path d="M.2 -24 q2 -2 4 -1" fill="none" stroke="#fff0d4" stroke-width="1.3" />
      </g>
    {/each}
    <path d={flank[n === 1 ? 0 : 1]} fill={`hsl(${6+17*brown} 42% ${50-25*brown}%)`} />
    <path d={surface} fill={color} />
    {#each bones.slice(0,n*3) as i (i)}
      <g transform="translate({8+i*16} {0.5*(i%3)})">
        {#if underside}
          <path d="M1 -20 Q6 -13 3 -2 L-2 12 Q-4 15 -7 11 Q-2 0 -2 -9 Q-3 -18 1 -20Z" fill={brown > .4 ? '#dbb58c' : '#f0d7c5'} stroke={brown > .4 ? '#885537' : '#b07d70'} />
          <path d="M-1 -14 q3 9 -4 22" stroke="#fae4bf" fill="none" stroke-width="1.45" />
        {:else}
          <path d="M1 -16 Q6 -12 3 -3 Q2 3 -2 8" stroke={`hsl(${10+16*brown} 47% ${76-26*brown}%)`} stroke-width="3.4" fill="none" />
          <path d="M-3 -11 q2 8 -1 13" stroke={`hsl(${7+15*brown} 38% ${56-25*brown}%)`} fill="none" />
        {/if}
        <path d="M-6 10 q3 1 4 0" stroke="#efc39f" fill="none" opacity=".8" />
      </g>
    {/each}
    {#each sections.slice(0,n) as i (i)}
      <g transform="translate({i*48} 0)">
        {#if !underside}<path d="M5 -9 q4 -4 9 -2 t8 -2 m3 12 q4 -5 10 -2 l6 -2 M8 5 q4 1 6 -3" stroke={brown > .52 ? '#cc936a' : '#f5d2ba'} fill="none" stroke-width="1.5" />{/if}
        {#if brown > 0}<path d="M4 5 l5 2 3 -1 m8 -21 3 -1 2 1 m7 12 6 -2 m2 13 4 -1" stroke="#653b29" stroke-width="2.3" opacity={brown} fill="none" />{/if}
        {#if seasoning > 0}<g opacity={seasoning} stroke="none">{#each grain as s,j (s)}<ellipse cx={s[0]} cy={s[1]} rx="1" ry=".73" fill={j%2 ? '#453930' : '#f4e3bf'} />{/each}</g>{/if}
      </g>
    {/each}
  </g>
{/snippet}

{#snippet portion(brown = 0, underside = false, seasoning = 1, roast = 0)}
  <g transform="translate(-24 0)">{@render rack(1,brown,underside,seasoning,roast)}</g>
{/snippet}
{#snippet gloss(amount: number)}
  <path d="M-19 0 q4 3 8 0 t9 -2 q5 1 9 -3 t12 -2 M7 5 l9 -2" fill="none" stroke="#edc079" stroke-width="2.5" opacity={.88*amount} pathLength="1" stroke-dasharray="{amount} 2" />
{/snippet}
{#snippet roaster(water: number, cooked = 0)}
  {@render pot('#996b49')}
  {#if water > 0}
    <ellipse cx={87+73*water} cy={97-3*water} rx={93*water} ry={23*water} fill={cooked ? '#98603b' : '#b68c60'} stroke="none" />
    <g transform="translate({87+73*water} {97-3*water}) scale({water}) translate(-160 -94)">
      <path d="M73 94 q5 -7 20 -10 m130 22 q15 -3 23 -10 M116 112 q20 4 41 3" fill="none" stroke="#f1d2a3" stroke-width="2.1" />
    </g>
  {/if}
{/snippet}
{#snippet onions(drop: number, cooked = 0)}
  {@const tilt = -23*ease(drop,.02,.22)}
  {@const angle = tilt*Math.PI/180}
  {@const cos = Math.cos(angle)}
  {@const sin = Math.sin(angle)}
  {@const visible = ease(drop,0,.07)}
  {#if drop>0 && drop<.98}
    <g transform="translate(163 56) rotate({tilt}) scale(.70 .72) translate(62 0)" opacity={visible*(1-ease(drop,.86,.98))}>{@render plate()}</g>
  {/if}
  {#each arcs as a,i (a)}
    {@const release = .24+.035*i}
    {@const slide = ease(drop,release-.14,release)}
    {@const fall = ease(drop,release,release+.19)}
    {@const dx = .70*(25+i%5*20)*(1-slide)}
    {@const dy = .72*(-8+Math.floor(i/5)*8)*(1-slide)}
    {@const x = mix(163+dx*cos-dy*sin,160+a[0],fall)}
    {@const y = mix(56+dx*sin+dy*cos,94+a[1],fall*fall)}
    {#if visible>0}
      <g transform="translate({x} {y}) rotate({mix(tilt,a[2],fall)}) scale({mix(.62,.94+.08*(i%3),fall)} {mix(.66,.86-.31*cooked,fall)})" opacity={visible}>{@render strip(i,cooked*.57)}</g>
    {/if}
  {/each}
{/snippet}
{#snippet cover(open: number)}
  <g transform="translate({160+38*open} {91-69*open}) rotate({-5*open}) scale({1-.23*open} {1-.59*open})">{@render lid()}</g>
{/snippet}
