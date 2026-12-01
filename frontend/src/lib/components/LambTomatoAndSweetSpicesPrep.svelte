<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import SoupPrep from './SoupPrep.svelte';
  import GingerGarlic from './ChickenFriedRiceCuts.svelte';
  import Tomatoes from './GigantesPlakiTomatoes.svelte';
  import Fennel from './FennelDauphinoisePrep.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bulb } from './FennelDauphinoiseFood.svelte';
  import { slice } from './LambTomatoAndSweetSpicesFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const xs=[-32,-19,-10,-2,7,17,32], ys=[-26,-11,-1,10,26];
  const bunches=[85,196];
  const sections=[0,1,2,3,4,5,6];
</script>

{#snippet herbs(t:number)}
  {@const lanes=3*part(t,.02,.36)}
  {@const cross=10*part(t,.39,.95)}
  {@render board()}
  <defs>
    <g id="{id}-parsley"><path d="M-30 6 Q-9 4 22 -6 M-14 3 -5 -12 M-5 1 5 13" fill="none" stroke="#45763a" stroke-width="2.5"/><g fill="#599848" stroke="#44763b" stroke-width="1.2"><path d="M-6 -9 -12 -15 -8 -15 -10 -22 -4 -19 -2 -24 0 -18 6 -19 3 -14 7 -14 0 -9Z M2 11 -2 6 4 8 4 3 9 10 14 9 12 14 15 15 7 19 2 17 -2 18Z M9 -3 8 -11 14 -8 16 -15 20 -10 26 -14 25 -8 31 -9 27 -3 31 -1 22 2 18 6 16 2 11 5Z"/></g></g>
    <g id="{id}-coriander">{@render sprig()}</g>
  </defs>
  {#each bunches as x,i (x)}{#each ys.slice(0,-1) as y,r (y)}{#each xs.slice(0,-1) as left,c (left)}
    {@const next=xs[c+1]}
    {@const slit=Math.min(r,2)+.07+.57*(x+next-48)/189}
    {@const split=ease(lanes,slit,slit+.10)}
    {@const offset=(r-1.5)*3*split}
    {@const hit=5*i+Math.min(c,4)+.10+.56*(ys[r+1]+offset+36)/72}
    {@const free=ease(cross,hit,hit+.17)}
    <clipPath id="{id}-herb-{i}-{r}-{c}"><rect x={left} {y} width={next-left} height={ys[r+1]-y}/></clipPath>
    <g transform="translate({x+(c-2.5)*3.2*free} {123+offset+((r-1.5)*2+(c%2)*2)*free}) rotate({((c*41+r*37)%95-47)*free} {(left+next)/2} {(y+ys[r+1])/2})"><use href="#{id}-{i?'coriander':'parsley'}" clip-path="url(#{id}-herb-{i}-{r}-{c})"/></g>
  {/each}{/each}{/each}
  {#if t<.38}{@const k=Math.min(2,Math.floor(lanes))}{@const f=lanes-k}<g opacity={ease(t,0,.02)*(1-ease(t,.36,.38))}><ChefKnife transform="translate({48+189*(part(f,.07,.64)-ease(f,.72,1))} {123+mix(ys[k+1],ys[Math.min(3,k+2)],ease(f,.72,1))-15*Math.sin(Math.PI*ease(f,.72,1))}) rotate(-144) scale(.51) translate(48 22)"/></g>
  {:else if t<.99}{@const k=Math.min(9,Math.floor(cross))}{@const f=cross-k}{@const xn=(n:number)=>bunches[Math.floor(n/5)]+xs[n%5+1]}<g opacity={ease(t,.38,.39)*(1-ease(t,.95,.99))}><ChefKnife transform="translate({mix(xn(k),xn(Math.min(9,k+1)),ease(f,.78,1))} {87+72*(part(f,.10,.66)-ease(f,.70,.96))}) rotate(-104) scale(.56) translate(48 22)"/></g>{/if}
{/snippet}

{#snippet fennel()}
  {@const pan=ease(p,.31,.44)}
  {@const time=part(p,.44,.95)*6}
  {@const n=Math.min(5,Math.floor(time))}
  {@const f=time-n}
  {#if p<.44}<g opacity={1-pan}><Fennel step={2} progress={part(p,0,.32)}/></g>{/if}
  <g opacity={pan}>
    {@render board()}
    <defs><g id="{id}-bulb">{@render bulb()}</g></defs>
    {#each sections as i (i)}
      {@const right=36-i*72/7}
      {@const left=right-72/7}
      {@const release=ease(time,Math.min(i,5)+.66,Math.min(i,5)+.97)}
      {@const centre=102+(left+right)/2}
      {@const x=mix(centre,258-i*31.5,release)}
      <clipPath id="{id}-fennel-{i}"><rect x={left} y="-41" width={72/7} height="80"/></clipPath>
      {#if release<1}<g transform="translate({102+x-centre} 130)" opacity={1-release}><use href="#{id}-bulb" clip-path="url(#{id}-fennel-{i})"/></g>{/if}
      {#if release>0}<g transform="translate({x} {130+(i%2?2:-2)*release}) rotate({-13*release}) scale({.94+.16*Math.sin(i/6*Math.PI)} 1.26)" opacity={release}>{@render slice(i)}</g>{/if}
    {/each}
    {#if p<.99}<g opacity={1-ease(p,.95,.99)}><ChefKnife transform="translate({138-(n+1+(n<5?ease(f,.78,1):0))*72/7} {84+84*(part(f,.08,.66)-ease(f,.72,.96))}) rotate(-99) scale(.61) translate(48 22)"/></g>{/if}
  </g>
{/snippet}

{#if step===5}
  {@const shift=ease(p,.36,.51)}
  <clipPath id="{id}-aromatics"><rect x="0" y={93*shift} width="320" height="200"/></clipPath>
  <g transform="translate({47*shift} {-59*shift}) scale({1-.30*shift})"><g clip-path="url(#{id}-aromatics)"><SoupPrep step={1} progress={part(p,0,.36)}/></g></g>
  <g transform="translate({320-320*shift} 8)">{@render herbs(part(p,.50,1))}</g>
{:else if step===9}<GingerGarlic step={5} progress={p}/>
{:else if step===10}<Tomatoes step={p<.47?8:9} progress={p<.47?part(p,0,.47):part(p,.47,1)}/>
{:else if step===14}{@render fennel()}{/if}
