<svelte:options namespace="svg" />
<script lang="ts">
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { sheetDefs, sheet } from './RicePaperDumplingsFood.svelte';
  import { ingredient, load, parcel, kinds } from './VietnameseVegParcelsFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const offsets=[-1,3,-4,-1,1,4,-4];
  const paperWidth=.75, fillingWidth=1.16, crease=40;
  const rollY=(v:number)=>mix(20,-53,ease(v,.47,.97));
</script>

{#snippet fold(t:number,key:string)}
  {@const l=Math.cos(Math.PI*ease(t,.02,.22))}
  {@const r=Math.cos(Math.PI*ease(t,.17,.37))}
  {@const tuck=ease(t,.36,.53)}
  {@const advance=ease(t,.47,.97)}
  {@const front=mix(31,-66,advance)}
  {@const cyl=ease(t,.43,.59)}
  <defs>
    <g id="{key}-paper" transform="scale({paperWidth} 1)">{@render sheet(id)}</g>
    <clipPath id="{key}-middle"><rect x={-crease} y="-66" width={2*crease} height="132"/></clipPath>
    {#each [-1,1] as side (side)}<clipPath id="{key}-wing{side}"><rect x={side===-1?-66:crease} y="-66" width={66-crease} height="132"/></clipPath>{/each}
    <clipPath id="{key}-flat"><rect x="-66" y="-66" width="132" height={front+66}/></clipPath>
    <clipPath id="{key}-bottom"><rect x="-66" y="31" width="132" height="35"/></clipPath>
    <g id="{key}-skin">
      <g clip-path="url(#{key}-middle)"><use href="#{key}-paper"/></g>
      {#each [-1,1] as side (side)}
        <g transform="translate({crease*side} 0) scale({side<0?l:r} 1) translate({-crease*side} 0)"><g clip-path="url(#{key}-wing{side})"><use href="#{key}-paper"/></g></g>
      {/each}
    </g>
  </defs>
  <use href="#{key}-skin" clip-path="url(#{key}-flat)"/>
  {#if cyl<1}<g transform="translate(0 {rollY(t)}) scale({fillingWidth} 1)" opacity={1-cyl}>{@render load()}</g>{/if}
  {#if advance<1}
    <!-- After the sides close, the near edge lifts over the filling. The flat sheet then shortens at the moving roll. -->
    <g transform="translate(0 {31-77*advance}) scale(1 {Math.cos(Math.PI*tuck)}) translate(0 -31)" opacity={1-advance}>
      <use href="#{key}-skin" clip-path="url(#{key}-bottom)"/>
    </g>
    {#each [-1,1] as side (side)}
      {@const f=side<0?l:r}
      {#if f<0 && cyl<1}<g clip-path="url(#{key}-flat)" opacity={1-cyl}><g transform="translate({crease*side} 0) scale({f} 1) translate({-crease*side} 0)"><g clip-path="url(#{key}-wing{side})"><use href="#{key}-paper"/></g></g></g>{/if}
    {/each}
  {/if}
  {#if cyl>0}<g transform="translate(0 {rollY(t)}) scale(1 {.86+.14*cyl})" opacity={cyl}>{@render parcel(id)}
    {#if advance>0 && advance<1}<path d="M-34 {-7+14*((advance*2)%1)}q25 3 66 -.4" fill="none" stroke="#fffbe9" opacity={Math.sin(Math.PI*((advance*2)%1))*.85} stroke-width="2"/>{/if}
  </g>{/if}
{/snippet}

{@render sheetDefs(id)}
{#if step===11}
  {@const lay=ease(p,.02,.20)}
  {@const portions=7*part(p,.21,.97)}
  <g transform="translate(159 125) scale(1.03 1.38) translate(-160 -122)">{@render board()}</g>
  {#if lay<1}<g transform="translate({54-88*lay} 112) scale(.71 1.22)" opacity={1-lay}>{@render towel(.25)}</g>{/if}
  <g transform="translate({mix(54,159,lay)} {mix(110,125,lay)-25*Math.sin(Math.PI*lay)}) rotate({-10*Math.sin(lay*Math.PI)}) scale({mix(.54,1.26*paperWidth,lay)} {mix(.28,.78,lay)})">{@render sheet(id)}</g>
  {#if lay<1}<g transform="translate({mix(47,150,lay)} {mix(100,91,lay)-25*Math.sin(Math.PI*lay)}) scale(.57)" opacity={1-ease(lay,.88,1)}>{@render tongs(ease(lay,.86,1))}</g>{/if}
  {#each kinds as k (k)}
    {@const sx=28+k*44}
    {@const t=part(portions-k)}
    {@const carry=ease(t,.18,.77)}
    {@const grasp=ease(t,0,.18)-ease(t,.77,.94)}
    {@const x=mix(sx,159,carry)}
    {@const y=mix(39+(k%2)*4,125+.78*(20+offsets[k]),carry)-22*Math.sin(Math.PI*carry)}
    <g transform="translate({sx} {43+(k%2)*4}) scale(.316 .37)">{@render plate()}</g>
    <g transform="translate({x} {y}) scale({mix(.46,1.26*fillingWidth,carry)} {mix(.62,.78,carry)})">{@render ingredient(k)}</g>
    {#if t>0 && t<1}<g transform="translate({x+6} {y-16*(1-grasp)}) rotate({k>4?-52:-8}) scale(.58)" opacity={Math.min(1,grasp*5)}>{@render tongs(1-grasp)}</g>{/if}
  {/each}
  <g opacity={ease(p,.92,.99)} fill="none" stroke="#735b43" stroke-width="1.25">
    {#each [-1,1] as side (side)}
      <path d="M{159+side*50} 150v5m0 -2.5h{side*8.5}m0 -2.5v5"/>
      <text x={159+side*57} y="167" text-anchor="middle" fill="#604a35" stroke="none" font-size="12">1 cm</text>
    {/each}
  </g>
{:else if step===12}
  {@const frame=ease(p,.40,.52)}
  {@const bx=mix(159,101,frame)}
  {@const by=mix(125,132,frame)}
  {@const sx=mix(1.26,1.04,frame)}
  {@const sy=mix(.78,.68,frame)}
  <g transform="translate({bx} {by}) scale({mix(1.03,.65,frame)} {mix(1.38,1.22,frame)}) translate(-160 -122)">{@render board()}</g>
  <g transform="translate({251+144*(1-frame)} 131) scale(.94 1.77)">{@render plate()}</g>
  <g transform="translate(61 {54-90*(1-frame)}) scale(.63 .68)">{@render plate()}</g>
  <g transform="translate(162 {48-90*(1-frame)}) scale(.62 .66)">{@render plate()}</g>
  {#each [0,1,2] as i (i)}
    {@const f=i===0?part(p,0,.56):i===1?part(p,.555,.79):part(p,.79,.99)}
    {@const lay=i===0?1:ease(f,.015,.21)}
    {@const fill=i===0?1:ease(f,.20,.37)}
    {@const wrap=i===0?part(f,0,.73):part(f,.37,.81)}
    {@const transfer=i===0?ease(f,.77,1):ease(f,.81,.99)}
    {@const py=by+sy*rollY(1)}
    {#if i>0 && lay<1}
      <g transform="translate({mix(59+2*i,bx,lay)} {mix(50+i*2-90*(1-frame),by,lay)-19*Math.sin(Math.PI*lay)}) scale({mix(.51,sx*paperWidth,lay)} {mix(.17,sy,lay)})">{@render sheet(id)}</g>
    {/if}
    {#if i>0 && fill<1}
      {#if lay===1}<g transform="translate({bx} {by}) scale({sx*paperWidth} {sy})">{@render sheet(id)}</g>{/if}
      <g transform="translate({mix(162+i*2,bx,fill)} {mix(46+i*3-90*(1-frame),by+20*sy,fill)-21*Math.sin(Math.PI*fill)}) scale({mix(.62,sx*fillingWidth,fill)} {mix(.63,sy,fill)})">{@render load()}</g>
      {#if fill>0}<g transform="translate({mix(162+i*2,bx,fill)} {mix(46+i*3,by+20*sy,fill)-21*Math.sin(Math.PI*fill)}) scale(.54)">{@render tongs(0)}</g>{/if}
    {:else if transfer===0}<g transform="translate({bx} {by}) scale({sx} {sy})">{@render fold(wrap,id+'-parcel'+i)}</g>
    {:else}
      {@const x=mix(bx,251,transfer)}
      {@const y=mix(py,109+i*22,transfer)-23*Math.sin(Math.PI*transfer)}
      <g transform="translate({x} {y}) rotate({(-9+i*3)*transfer}) scale({mix(sx,.88,transfer)} {mix(sy,.77,transfer)})">{@render parcel(id)}</g>
      {#if transfer<1}<g transform="translate({x+4} {y-1}) scale(.57)" opacity={Math.sin(Math.PI*transfer)**.4}>{@render tongs(.04)}</g>{/if}
    {/if}
  {/each}
{/if}
