<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import OnionPrep, { peeledOnion } from './OnionPrep.svelte';
  import Skillet from './Skillet.svelte';
  import { board, bowl, sieve, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { leg, lobe, beef, root, leek, herbs, onion, peel, cookedDie } from './MeatCroquettesFood.svelte';
  import { peeler } from './BeefStewTools.svelte';
  import { shower } from './RatatouilleFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fork, burner } from './CarbonaraFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  let {step, progress:p}: {step:number;progress:number}=$props();
  const id=$props.id();
  const roots = [[60,99,0],[177,98,0],[61,128,1],[178,128,1],[110,147,2]];
  const ends = [-3,30,57,90];
  const cols = [104,132,157,191];
</script>

{#snippet blade(x:number,y:number,down:number,size=.66)}
  <ChefKnife transform="translate({x-6} {y+12-23*(1-down)}) rotate(-89) scale({size}) translate(48 22)" />
{/snippet}
{#if step===1}
  {@const t=part(p,.035,.92)*2}
  {@const n=Math.min(1,Math.floor(t))}
  {@const f=t-n}
  {@const move=ease(f,.77,1)*(1-n)}
  {@render board()}
  {#each [123,223] as x,i (x)}
    {@const cut=ease(t,i+.5,i+.9)}
    <g transform="translate({x} {i?132:107}) scale(.94)">
      {@render leg()}
      <clipPath id="{id}-trim{i}"><rect x="-65" y="-22" width="25" height="50"/></clipPath>
      <g transform="translate({-22*cut} {18*cut}) rotate({-17*cut} -50 2)"><g clip-path="url(#{id}-trim{i})">{@render lobe()}</g></g>
    </g>
  {/each}
  {#if p<.97}<g opacity={1-ease(p,.88,.97)}>{@render blade(mix(n?185:85,185,move),mix(n?132:107,132,move),ease(f,.04,.5)-ease(f,.56,.82))}</g>{/if}
{:else if step===5}
  {@const run=part(p,.08,.88)}
  {@const shift=39*(ease(run,0,.2)-2*ease(run,.2,.77)+ease(run,.77,1))}
  <g transform="translate({139+shift} 124) scale(.93)"><g transform="scale(1.3 1.05)">{@render sieve()}</g>
    {#each [[-72,-2,0],[-71,3,0],[-33,-7,1],[-29,-1,1],[19,4,2]] as r,i (r)}<g transform="translate({r[0]} {r[1]}) rotate({i%2?-21:-13}) scale(.49)">{@render root(r[2])}</g>{/each}
    <g transform="translate(13 -6) rotate(-17) scale(.65)">{@render leek()}</g>
    {#each [46,53,60] as x,i (x)}<g transform="translate({x} {-4+i*3}) rotate({-28+i*12}) scale(.64)">{@render herbs(i===2)}</g>{/each}
  </g>
  {@render shower(160,34,72,ease(p,.02,.1)-ease(p,.86,.96))}
  {#each [0,1,2,3,4,5,6,7] as i (i)}{@const f=(p*5+i*.27)%1}<ellipse cx={157+(i%2?1:-1)*f*20} cy={121-Math.sin(f*Math.PI)*9+f*7} rx="1.7" ry="2.3" fill="#a2d8e1" stroke="none" opacity={(ease(p,.06,.12)-ease(p,.88,.99))*(1-f)}/>{/each}
{:else if step===6}
  {@const strips=part(p,.02,.43)*roots.length}
  {@const k=Math.min(4,Math.floor(strips))}
  {@const sf=strips-k}
  {@const travel=part(p,.45,.95)*10}
  {@const c=Math.min(9,Math.floor(travel))}
  {@const f=travel-c}
  {@const r=roots[Math.floor(c/2)]}
  {@const next=Math.min(9,c+1)}
  {@const nr=roots[Math.floor(next/2)]}
  {@const go=ease(f,.8,1)}
  {@render board()}
  {#each roots as [x,y,kind],i (x)}
    {@const strip=ease(strips,i+.12,i+.8)}
    <g transform="translate({x} {y}) scale(.92 .76)">
      {#each [0,1,2] as j (j)}
        {@const first=ease(travel,2*i+.5,2*i+.85)}
        {@const second=ease(travel,2*i+1.5,2*i+1.85)}
        <clipPath id="{id}-root{i}-{j}"><rect x={ends[j]} y="-28" width={ends[j+1]-ends[j]} height="54"/></clipPath>
        <g transform="translate({j===0?-8*first:j===1?0:8*second} {j===1?0:2*(j===0?first:second)})">
          <g clip-path="url(#{id}-root{i}-{j})">{@render root(kind,strip)}</g>
          {#if j>0 && (j===1?first:second)>0}<path d="M{ends[j]} {kind===2?-12:j===1?-4:-9} q-5 5 0 {kind===2?27:j===1?10:17}" fill={kind===0?'#ffc17b':'#f6ead0'} stroke="#b3966b" stroke-width="1.2" opacity={j===1?first:second}/>{/if}
        </g>
      {/each}
      {#if strip>0}<path d="M-5 7 q10 -1 7 4 q-4 5 10 2 t9 2" transform="translate({25*strip} {14*strip})" fill="none" stroke={['#cb7836','#bba67b','#a38d66'][kind]} stroke-width="2.5" pathLength="1" stroke-dasharray="{strip} 2"/>{/if}
    </g>
  {/each}
  {#if p<.45}<g transform="translate({roots[k][0]+mix(72,10,ease(sf,.05,.79))} {roots[k][1]-7-14*(1-ease(sf,.01,.09)+ease(sf,.81,.97))}) rotate(19) scale(.89)" opacity={1-ease(p,.42,.45)}>{@render peeler()}</g>
  {:else if p<.99}<g opacity={1-ease(p,.94,.99)}>{@render blade(mix(r[0]+ends[1+c%2]*.92,nr[0]+ends[1+next%2]*.92,go),mix(r[1],nr[1],go),ease(f,.05,.50)-ease(f,.58,.82),.57)}</g>{/if}
{:else if step===7}
  {#if p<.32}<OnionPrep action="peel" progress={part(p,0,.32)}/>
  {:else}
    {@const split=ease(p,.47,.59)}
    {@const rinse=ease(p,.60,.77)}
    {@render board()}
    {#each [-1,1] as side (side)}
      <clipPath id="{id}-half{side}"><rect x={side===-1?98:148} y="73" width="50" height="79"/></clipPath>
      <g transform="translate({side*14*split} {2*split}) rotate({side*12*split} 148 127)"><g clip-path="url(#{id}-half{side})">{@render peeledOnion()}</g>
        {#if split>0}<path d="M148 81 Q{148-side*12*split} 103 148 145 Q{148+side*7*split} 121 148 81Z" fill="#fff2cd" stroke="#c6b689" stroke-width="1.4"/>{/if}
      </g>
    {/each}
    <g transform="translate(246 {176-35*rinse}) scale(.47)" opacity={ease(p,.56,.67)}>{@render sieve()}</g>
    {#each [0,1,2] as i (i)}<g transform="translate({mix(224+i*9,237+i*9,rinse)} {mix(150+i%2*4,139+i%2*2,rinse)-13*Math.sin(Math.PI*rinse)}) scale(.79)">{@render peel(i)}</g>{/each}
    {#if p<.61}{@render blade(148,130,ease(p,.32,.47)-ease(p,.5,.61),.81)}{:else}<g opacity={ease(p,.59,.7)}>{@render shower(247,67,61,ease(p,.7,.76)-ease(p,.9,.98))}</g>{/if}
  {/if}
{:else if step===8}
  {@const heat=ease(p,.27,.87)}
  {@const lift=ease(p,.78,.96)}
  {@render burner(146,170,1)}<Skillet/>
  {#each [-1,1] as side,i (side)}{@const down=ease(p,i*.12,i*.12+.26)}
    <g transform="translate({146+side*40} {mix(65,121+side*5,down)-lift*9*i}) rotate({side*7-13*lift*i}) scale(.86)">{@render onion(heat, lift*i)}</g>
  {/each}
  {#if lift>0}<g transform="translate(204 {116-9*lift}) scale(.64)" opacity={lift}>{@render tongs(0)}</g>{/if}
{:else if step===14}
  {@const cool=1-ease(p,.02,.19)}
  {@const off=ease(p,.23,.55)}
  {@const skin=ease(p,.57,.91)}
  {@render board()}
  <g transform="translate(59 114) scale(.53 .47)">{@render bowl()}</g>
  <g transform="translate(236 143) scale(.55)">{@render plate()}</g>
  <g transform="translate(235 138) scale(.76)">{@render beef(1)}</g>
  <g transform="translate(156 121) scale(.98)">{@render leg(1,off,skin)}</g>
  {#each [-1,1] as side (side)}<path d="M{149+side*12} 92 q-5 -7 0 -12 t1 -11" transform="translate(0 {-8*(1-cool)})" fill="none" stroke="#d5c8ae" opacity={cool}/>{/each}
  {#if p>.17 && p<.60}<g transform="translate({176+22*off} {111-25*off}) rotate(8) scale(.86)" opacity={ease(p,.17,.23)-ease(p,.53,.6)}>{@render fork()}</g>
    <g transform="translate({139-22*off} {122+8*off}) rotate(-53) scale(.83)" opacity={ease(p,.17,.23)-ease(p,.53,.6)}>{@render fork()}</g>{/if}
  {#if p>.51}<g transform="translate({118-62*skin} {109-3*skin-20*ease(p,.92,1)}) scale(.63)" opacity={ease(p,.51,.57)-ease(p,.91,1)}>{@render tongs(0)}</g>{/if}
{:else if step===15}
  {#each [77,219] as x,i (x)}
    {@const local=part(p,.045*i,.955+.045*i)}
    <g transform="translate({x} 125) scale(.53 .68) translate(-150 -122)">
      {#if local<.31}<OnionPrep action="peel" progress={part(local,0,.31)}/>
      {:else}
        {@const score=part(local,.31,.52)*2}
        {@const t=part(local,.52,.96)*2}
        {@const n=Math.min(1,Math.floor(t))}
        {@const f=t-n}
        {@render board()}
        {@const released=Number(t>=.50)+Number(t>=1.50)}
        {#if released<2}
          <clipPath id="{id}-uncut{i}"><rect x={cols[released]} y="72" width="93" height="82"/></clipPath>
          <g clip-path="url(#{id}-uncut{i})">{@render peeledOnion()}
            {#each [104,125] as y,j (y)}<path d="M{j?184:174} {y} h-{j?75:57}" stroke="#b09a68" stroke-width="2" pathLength="1" stroke-dasharray="{ease(score,j+.10,j+.74)} 2"/>{/each}
          </g>
        {/if}
        {#each [0,1,2] as col (col)}
          {#if released>col || released===2}
            {@const apart=ease(t,Math.min(col,1)+.50,Math.min(col,1)+.9)}
            {#each [0,1,2] as row (row)}
              {@const dx=119+col*28+(col-1)*19*apart+Math.sin(col+row*4)*10*apart}
              {@const dy=101+row*18+Math.cos(col*3+row)*9*apart}
              <g transform="translate({dx} {dy}) rotate({(row*33-col*19)*apart}) scale(1.85 1.65)">{@render cookedDie(0)}</g>
            {/each}
          {/if}
        {/each}
        {#if local<.52}{@const j=Math.min(1,Math.floor(score))}<ChefKnife transform="translate({184-46*ease(score-j,.05,.74)} {j?124:100}) scale(.65) translate(48 22)"/>
        {:else if local<.98}<g opacity={1-ease(local,.9,.98)}>{@render blade(mix(cols[1+n],157,ease(f,.78,1)),129,ease(f,.03,.5)-ease(f,.56,.81))}</g>{/if}
      {/if}
    </g>
  {/each}
{/if}
