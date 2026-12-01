<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep from './OnionPrep.svelte';
  import TomatoDice from './ShakshukaDice.svelte';
  import ScallionChop from './PotatoSaladPrep.svelte';
  import { board, part, mix, ease, onionDie } from './ZucchiniKitchen.svelte';
  import { chunk, whole } from './RatatouilleFood.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { gloves, pepperHalf, pepperNotch } from './JamaicanSteamedCabbageFood.svelte';
  let {progress:p}: {progress:number}=$props();
  const id=$props.id();
  const stops=[0,.188,.386,.593,.795,1];
  const camera=$derived(ease(p,.171,.204)+ease(p,.365,.4)+ease(p,.567,.606)+ease(p,.775,.813));
  const ys=[-32,-6,6,23];
</script>

<!-- One board per task. The next board enters only as the last cut on this one finishes. -->
{#snippet chopped(pepper:boolean,t:number)}
  {@const centers=pepper ? [157] : [76,131,186,241]}
  {@const scale=pepper ? 1.83 : .87}
  {@const y=121}
  {@const xs=pepper ? [-32,-16,0,16,32] : [-32,0,32]}
  {@const cols=pepper ? [0,1,2,3] : [0,1]}
  {@const cuts=cols.length-1}
  {@const strokes=centers.length*cuts}
  {@const top=pepper ? -22 : -33}
  {@const bottom=29}
  {@const horizontal=2*part(t,.014,.37)}
  {@const vertical=strokes*part(t,.39,.945)}
  {@const x0=centers[0]-34*scale}
  {@const x1=centers[centers.length-1]+34*scale}
  {@const source=id+(pepper?'bonnet':'garlic')}
  <defs>
    <clipPath id="{source}-notch"><path d={pepperNotch}/></clipPath>
    <g id="{source}">{#if pepper}<g clip-path="url(#{source}-notch)">{@render pepperHalf()}</g>{:else}{@render whole('garlic')}{/if}</g>
    {#each [0,1,2] as r (r)}{#each cols as c (c)}
      <clipPath id="{source}-cell{r}-{c}"><rect x={xs[c]} y={ys[r]} width={xs[c+1]-xs[c]} height={ys[r+1]-ys[r]}/></clipPath>
    {/each}{/each}
  </defs>
  {#each centers as cx,h (cx)}
    <g transform="translate({cx} {y}) scale({scale})">
      {#each [0,1,2] as r (r)}
        {#each cols as c (c)}
          {@const sx=cx+xs[c+1]*scale}
          {@const pass=.08+.59*(sx-x0)/(x1-x0)}
          {@const up=-4*ease(horizontal,pass,pass+.15)*Number(r===0)}
          {@const lower=4*ease(horizontal,1+pass,1+pass+.15)*Number(r===2)}
          {@const hit=.08+.54*(ys[r+1]+up+lower-top)/(bottom-top)}
          {@const first=h*cuts+Math.min(c,cuts-1)}
          {@const open=ease(vertical,first+hit,first+hit+.23)}
          {@const gap=c===cuts ? 5*open : -3.2*(cuts-c)*open}
          <g transform="translate({gap} {up+lower+1.5*(c%3-1)*open}) rotate({((c*7+r*5)%23-11)*open} {(xs[c]+xs[c+1])/2} {(ys[r]+ys[r+1])/2})"><use href="#{source}" clip-path="url(#{source}-cell{r}-{c})" /></g>
        {/each}
      {/each}
    </g>
  {/each}
  {#if t>0 && t<.385}
    {@const k=Math.min(1,Math.floor(horizontal))}
    {@const f=horizontal-k}
    {@const back=ease(f,.72,1)}
    <g opacity={ease(t,0,.015)-ease(t,.369,.385)}><ChefKnife transform="translate({mix(x0,x1,part(f,.08,.67)-back)} {y+scale*mix(ys[k+1],ys[Math.min(2,k+2)],back)-19*Math.sin(Math.PI*back)}) rotate(-111) scale(.56) translate(48 22)" /></g>
  {:else if t>=.385 && t<.98}
    {@const i=Math.min(strokes-1,Math.floor(vertical))}
    {@const f=vertical-i}
    {@const next=Math.min(strokes-1,i+1)}
    {@const bx=(k:number)=>centers[Math.floor(k/cuts)]+scale*xs[1+k%cuts]}
    <g opacity={ease(t,.385,.40)-ease(t,.945,.98)}><ChefKnife transform="translate({mix(bx(i),bx(next),ease(f,.83,1))} {y+scale*(top+(bottom-top)*(part(f,.08,.62)-ease(f,.67,.87)))}) rotate(-120) scale(.55) translate(48 22)"/></g>
  {/if}
{/snippet}

{#each [0,1,2,3,4] as station (station)}
  {@const x=(station-camera)*320}
  {@const t=part(p,stops[station]+(station? .017 : .007),stops[station+1]-(station===4?.02:.019))}
  <!-- Hide offscreen boards without remounting their scoped SVG definitions on rewind. -->
  <g transform="translate({x} 3)" display={Math.abs(x)<315 ? 'inline' : 'none'}>
      {#if station===0}
        {@render board()}
        <g transform="translate(153 119) scale(1.25)"><TomatoDice kind="tomato" progress={t}/></g>
      {:else if station===1}<OnionPrep action="dice" progress={t}/>
      {:else if station===2}{@render board()}{@render chopped(false,t)}
      {:else if station===3}<ScallionChop step={4} progress={t}/>
      {:else}
        {@render board()}
        <!-- The pepper is the last thing on the cutting board; other chopped ingredients are set aside. -->
        <g transform="translate(88 49) scale(.96)">{@render plate()}
          {#each [0,1,2] as j (j)}
            <g transform="translate({-35+j*6} {-3+j%2*4}) scale(.64)">{@render chunk('tomato',0)}</g>
            <g transform="translate({-8+j*6} {-2+j%2*4}) scale(.8)">{@render onionDie()}</g>
            <g transform="translate({26+j*5} {-2+j%2*3}) scale(.64)">{@render ring(j)}</g>
            <path d="M0 -3 l3 1 -1 4 -4 -.5Z" transform="translate({11+j*3} {2-j%2*3})" fill="#ede3b9" stroke="#b3a17a" stroke-width=".8"/>
          {/each}
        </g>
        <g transform="translate(63 117) rotate(-11)">{@render gloves()}</g>
        {@render chopped(true,t)}
      {/if}
  </g>
{/each}
