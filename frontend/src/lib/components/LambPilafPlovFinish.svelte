<svelte:options namespace="svg" />
<script lang="ts">
  import { plate, steam } from './PierogiFood.svelte';
  import { pot } from './OssobucoFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { finished } from './LambPilafPlovFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  // The boundaries interlock: at the serving dish they reassemble the same pilaf.
  const cuts=[
    'M52 56H160Q152 67 158 77Q168 87 160 93Q148 102 132 96Q116 88 103 95Q85 104 70 95Q58 92 52 96Z',
    'M160 56H268V91Q251 99 235 95Q221 90 207 94Q192 99 181 92Q169 86 160 93Q168 87 158 77Q152 67 160 56Z',
    'M52 96Q58 92 70 95Q85 104 103 95Q116 88 132 96Q148 102 160 93Q149 102 157 111Q168 122 159 131H52Z',
    'M160 93Q169 86 181 92Q192 99 207 94Q221 90 235 95Q251 99 268 91V131H159Q168 122 157 111Q149 102 160 93Z',
  ];
  const centers=[[119,84],[202,83],[119,101],[203,100]];
  const parsley=[[-17,2,17,133,126,-19],[0,-3,-12,172,111,-49],[17,0,9,192,132,21]];
  const srcS=.60;
  const finalS=1.09;
</script>

{#snippet platter(x:number,y:number,s:number)}
  <g transform="translate({x} {y+3*s}) scale({s*1.80} {s*1.93})">{@render plate()}</g>
{/snippet}
{#if step===18}
  {@const t=4*part(p,.026,.841)}
  {@const n=Math.min(3,Math.floor(t))}
  {@const f=t-n}
  {@const zoom=ease(p,.85,.985)}
  {@const srcX=94}
  {@const srcY=111}
  {@const dstX=mix(233,160,zoom)}
  {@const dstY=mix(138,128,zoom)}
  {@const dstS=mix(.66,finalS,zoom)}
  {@const cx=centers[n][0]}
  {@const cy=centers[n][1]}
  {@const sx=srcX+(cx-160)*srcS}
  {@const sy=srcY+(cy-93)*srcS}
  {@const tx=dstX+(cx-160)*dstS}
  {@const ty=dstY+(cy-93)*dstS}
  {@const gather=ease(f,.11,.31)}
  {@const carry=ease(f,.31,.67)}
  {@const dump=ease(f,.67,.85)}
  {@const away=ease(f,.85,1)}
  {@const lift=30*Math.sin(carry*Math.PI)+15*carry}
  {@const spoonX=mix(sx,tx,carry)}
  {@const spoonY=mix(sy,ty,carry)-lift}
  {@const next=centers[Math.min(3,n+1)]}
  <defs>
    <g id="{id}-pilaf">{@render finished()}</g>
    {#each cuts as d,i (d)}<clipPath id="{id}-portion{i}"><path {d}/></clipPath>{/each}
  </defs>
  {#if zoom<1}<g transform="translate({srcX} {srcY}) scale({srcS}) translate(-160 -93)" opacity={1-zoom}>{@render pot('#886d51')}</g>{/if}
  {@render platter(dstX,dstY,dstS)}
  <g transform="translate({dstX} {dstY-5}) scale({dstS})">{@render steam(p,.32+.43*t/4)}</g>
  {#if t<4}
    {@const nextX=n===3?tx+20:srcX+(next[0]-160)*srcS}
    {@const nextY=n===3?ty-38:srcY+(next[1]-93)*srcS-21}
    <g transform="translate({mix(spoonX,nextX,away)} {mix(spoonY+1-21*(1-ease(f,0,.13)),nextY,away)-20*Math.sin(away*Math.PI)}) rotate({-37*dump*(1-away)}) scale(1.04)" opacity={1-(n===3?away:0)}>{@render spoon()}</g>
  {/if}
  {#each centers as c,i (c)}
    {@const active=i===n && t<4}
    {@const plated=i<n || t===4}
    {@const x=plated?dstX+(c[0]-160)*dstS:active?spoonX:srcX+(c[0]-160)*srcS}
    {@const y=plated?dstY+(c[1]-93)*dstS:active?spoonY+lift*dump:srcY+(c[1]-93)*srcS}
    {@const s=plated?dstS:active?mix(mix(srcS,.26,gather),dstS,dump):srcS}
    <g transform="translate({x} {y}) scale({s}) translate({-c[0]} {-c[1]})"><use href="#{id}-pilaf" clip-path="url(#{id}-portion{i})"/></g>
  {/each}
  {#if t<4}<g transform="translate({srcX} {srcY-6}) scale(.7)">{@render steam(p,.8*(1-t/4))}</g>{/if}
{:else if step===19}
  {@const t=3*part(p,.025,.94)}
  {@const n=Math.min(2,Math.floor(t))}
  {@const f=t-n}
  {@const release=ease(f,.70,.85)}
  {@const leave=ease(p,.92,.995)}
  {@render platter(160,128,finalS)}
  <g transform="translate(160 128) scale({finalS}) translate(-160 -93)">{@render finished()}</g>
  <g transform="translate(160 105)">{@render steam(p,.65)}</g>
  {#if leave<1}<g transform="translate({103-80*leave} {59-15*leave}) scale(.69 .66)" opacity={1-leave}>{@render plate()}</g>{/if}
  {#each parsley as s,i (s)}
    {@const travel=ease(t,i+.26,i+.71)}
    {@const x=mix(103+s[0],s[3],travel)}
    {@const y=mix(58+s[1],s[4],travel)-26*Math.sin(Math.PI*travel)}
    <g transform="translate({x} {y}) rotate({mix(s[2],s[5],travel)}) scale(.59)">{@render sprig()}</g>
  {/each}
  {#if t<3}
    {@const s=parsley[n]}
    {@const travel=ease(f,.26,.71)}
    {@const ret=ease(f,.85,1)}
    {@const next=parsley[Math.min(2,n+1)]}
    {@const x=mix(mix(103+s[0],s[3],travel),n===2?s[3]+30:103+next[0],ret)}
    {@const y=mix(mix(58+s[1],s[4],travel)-26*Math.sin(Math.PI*travel),n===2?s[4]-45:58+next[1]-18,ret)}
    <g transform="translate({x-5} {y-18*(1-ease(f,0,.16))-19*Math.sin(Math.PI*ret)}) rotate(6) scale(.64)" opacity={1-(n===2?ret:0)}>{@render tongs(1-ease(f,.13,.26)+release*(1-ret))}</g>
  {/if}
{/if}
