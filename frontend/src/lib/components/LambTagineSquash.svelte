<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { half, contour } from './PorotosGranadosChileanBeanStewFood.svelte';
  import { cube } from './RoastedPumpkinWithFetaFood.svelte';
  import { plate } from './PierogiFood.svelte';

  let {progress:p}: {progress:number} = $props();
  const id = $props.id();
  const centres = [86,142];
  const edges = [-66,-49,-32,-15,2,19,36,53,71];
  const rows = [-37,-8,8,37];
  const cells = centres.flatMap((y,h) => rows.slice(0,-1).flatMap((lo,r) =>
    edges.slice(0,-1).map((left,c) => {
      const right=edges[c+1], cx=(left+right)/2;
      const cy=(r-1)*(cx<1?13:cx<19?16:cx<53?22:17);
      return {key:`${h}-${r}-${c}`, y,h,r,c,lo,hi:rows[r+1],left,right,cx,cy};
    })
  ));
  const along = $derived(4*part(p,.025,.285));
  const cross = $derived(7*part(p,.30,.725));
  const tilt = $derived(ease(p,.77,.85));
  const aside = $derived(ease(p,.94,.995));
  const slope = $derived(Math.tan(7*tilt*Math.PI/180));
  const dishX = $derived(355-96*ease(p,.705,.79)-71*aside);
  const zoom = $derived(1+.64*aside);
  const dishY = $derived(145-45*aside);
</script>

<defs>
  <g id="{id}-flesh">{@render half()}</g>
  <clipPath id="{id}-outline"><path d={contour}/></clipPath>
</defs>
<g transform="translate({-25*tilt-200*aside} {-27*tilt}) skewY({7*tilt}) translate(0 -38) scale(1 1.23)" opacity={1-aside}>{@render board()}</g>
{#if p>.705}<g transform="translate({dishX} {dishY}) scale({.83*zoom} {1.1*zoom})">{@render plate()}</g>{/if}

{#each cells as s (s.key)}
  {@const strip = (s.r-1)*4*ease(along,s.h*2+(s.r===2?1:0)+.72,s.h*2+(s.r===2?1:0)+.94)}
  {@const contact = .06+.66*(s.y+.70*s.hi+strip-48)/129}
  {@const release = ease(cross,Math.min(s.c,6)+contact,Math.min(s.c,6)+contact+.14)}
  {@const bx = 135+s.cx-(7-s.c)*2.9*release}
  {@const by = s.y+.70*s.cy+strip}
  {@const start = .801+.039*(7-s.c)/7+.007*s.h}
  {@const slide = ease(p,start,start+.09)}
  {@const lane = 3*s.h+s.r-2.5}
  {@const tx = dishX+zoom*((s.c-3.5)*9.4*(1-.055*Math.abs(lane))+((s.r+s.h)%2-.5)*3)}
  {@const ty = dishY+zoom*(lane*5.4+1.6*Math.sin((s.c+1)*(s.r+1)))}
  <clipPath id="{id}-c{s.key}"><rect x={s.left} y={s.lo} width={s.right-s.left} height={s.hi-s.lo}/></clipPath>
  <g transform="translate({mix(bx-25*tilt,tx,slide)} {mix(by-27*tilt+bx*slope,ty,slide)-8*Math.sin(Math.PI*slide)})">
    {#if release<1}
      <g transform="scale(1 .70) translate({-s.cx} {-s.cy})" opacity={1-release}><g clip-path="url(#{id}-c{s.key})"><use href="#{id}-flesh"/></g></g>
    {/if}
    {#if release>0}<g transform="rotate({((s.c*19+s.r*13+s.h*5)%37-18)*slide}) scale({mix(.78,.46*zoom,slide)} {mix(.61,.43*zoom,slide)})" opacity={release}>{@render cube()}</g>{/if}
  </g>
{/each}

{#if p<.30}
  {@const k = Math.min(3,Math.floor(along))}
  {@const f = along-k}
  {@const x = mix(-66,71,part(f,.08,.72))}
  {@const y = centres[Math.floor(k/2)]}
  {@const seam = k%2?8:-8}
  <g transform="translate(135 {y}) scale(1 .70)" clip-path="url(#{id}-outline)"><path d="M-66 {seam} H{x}" stroke="#b36d30" stroke-width="1.7" opacity={1-ease(f,.72,.92)}/></g>
  <g opacity={ease(f,0,.06)-ease(f,.77,.99)}><ChefKnife transform="translate({135+x} {y+.70*seam-18*(1-ease(f,0,.08))}) scale(-.55 .55) translate(48 22)"/></g>
{:else if p<.747}
  {@const k = Math.min(6,Math.floor(cross))}
  {@const f = cross-k}
  {@const x = 135+mix(edges[k+1],edges[Math.min(k+2,7)],ease(f,.87,1))}
  <g opacity={ease(p,.30,.31)-ease(p,.725,.747)}><ChefKnife transform="translate({x} {48+129*(part(f,.06,.72)-ease(f,.76,.87))}) rotate(-103) scale(.57) translate(48 22)"/></g>
{/if}
{#if aside>0}
  <g transform="translate({dishX+7} {dishY+42})" opacity={aside} stroke="#eed5a6" stroke-width="1.5">
    <path d="M-7 -4v4h14v-4" fill="none"/><text y="15" text-anchor="middle" stroke="none" fill="#fff1d2" font-family="sans-serif" font-size="13">1 cm</text>
  </g>
{/if}
