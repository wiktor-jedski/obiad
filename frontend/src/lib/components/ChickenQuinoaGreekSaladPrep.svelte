<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import Chilli from './ChiliConCarnePrep.svelte';
  import Garlic from './ChickenParmentierPrep.svelte';
  import { onionQuarter } from './FalafelPitaFood.svelte';
  import { mint } from './PotatoSaladFood.svelte';
  import { board, bowl, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { bowl as prepBowl } from './KitchenWok.svelte';
  import { tomato } from './RatatouilleFood.svelte';
  import { butter, softButter } from './PaprikaCreamPorkStewFood.svelte';
  import { fork } from './CarbonaraFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const flecks=sites(32), sides=[-1,1];
  const fruit=[[97,112,-6,.90],[173,110,7,.90],[243,137,-5,.81]];
  const leaves=[[-19,-7,-13],[1,-10,11],[18,-3,-9],[-15,5,18],[8,7,-14]];
  const xs=[-45,-25,-10,6,22,45], ys=[-29,-9,4,24];
  const columns=xs.slice(0,-1), rows=ys.slice(0,-1);
</script>

{#snippet chilliAndGarlic()}
  {@const chop=part(p,.29,.585)}
  {@const change=ease(p,.585,.655)}
  {@const last=ease(p,.905,.985)}
  {@const camera=mix(160+300*change,310,last)}
  {@const zoom=mix(1,.51,last)}
  <clipPath id="{id}-discard"><rect x="22" y="78" width="65" height="84"/></clipPath>
  <g transform="translate(160 115) scale({zoom}) translate({-camera} -115)">
    <g display={p<.29?'none':'inline'} transform="translate({-5*(1-ease(chop,0,.13))} {-(1-ease(chop,0,.13))})">
      <Chilli step={5} progress={chop}/>
    </g>
    <g display={chop<.19?'inline':'none'} transform="translate({-58*ease(chop,0,.19)} 0)" opacity={1-ease(chop,.05,.19)}>
      <g clip-path={p<.29?'none':`url(#${id}-discard)`}><Chilli step={4} progress={.664*part(p,.01,.29)}/></g>
    </g>
    <g transform="translate(300 0)"><Garlic step={8} progress={part(p,.66,.91)}/></g>
  </g>
{/snippet}

{#snippet onionAndMint()}
  {@render board()}
  <defs>
    <g id="{id}-onion">{@render onionQuarter()}</g>
    <g id="{id}-mint">{#each leaves as leaf (leaf)}<g transform="translate({leaf[0]} {leaf[1]}) rotate({leaf[2]})">{@render mint()}</g>{/each}</g>
  </defs>
  {#each ['onion','mint'] as kind,i (kind)}
    {@const t=part(p,i*.48,i*.48+.48)}
    {@const along=2*part(t,.035,.35)}
    {@const across=4*part(t,.39,.935)}
    {@const strips=Math.min(2,Math.floor(along+.34))}
    <g transform="translate({104+114*i} {121+4*i})">
      {#each rows as top,r (top)}
        {#if r<=strips}
          {@const dy=-(2-r)*2.5*ease(along,r+.66,r+.95)}
          {@const bottom=ys[r===strips?3:r+1]}
          {@const hit=.10+.56*(bottom+dy+34)/63}
          {@const cuts=Math.min(4,Math.floor(across+1-hit))}
          {#if cuts<4}
            <clipPath id="{id}-{kind}-rest{r}"><rect x={xs[cuts]} y={top} width={45-xs[cuts]} height={bottom-top}/></clipPath>
            <g transform="translate(0 {dy})"><use href="#{id}-{kind}" clip-path="url(#{id}-{kind}-rest{r})"/></g>
          {/if}
          {#each columns as left,c (left)}
            {#if c<cuts || cuts===4}
              {@const loose=ease(across,Math.min(c,3)+hit,Math.min(c,3)+hit+.23)}
              {@const dx=(c===4?4:-(5-c)*2)*loose}
              {@const scatter=((c*3+r*5)%7-3)*loose}
              <clipPath id="{id}-{kind}-bit{r}-{c}"><rect x={left} y={top} width={xs[c+1]-left} height={bottom-top}/></clipPath>
              <g transform="translate({dx} {dy+scatter}) rotate({scatter*4} {(left+xs[c+1])/2} {(top+bottom)/2})"><use href="#{id}-{kind}" clip-path="url(#{id}-{kind}-bit{r}-{c})"/></g>
            {/if}
          {/each}
        {/if}
      {/each}
      {#if (i===0 || t>0) && t<.981}
        {@const cross=t>.37}
        {@const tick=cross?across:along}
        {@const last=cross?3:1}
        {@const n=Math.min(last,Math.floor(tick))}
        {@const f=tick-n}
        {@const travel=part(f,.10,.66)}
        {@const reset=ease(f,.76,1)}
        {@const guides=cross?xs:ys}
        {@const edge=mix(guides[n+1],guides[Math.min(last,n+1)+1],reset)}
        {@const x=cross?edge:(i?1:-1)*mix(-44,44,travel-reset)}
        {@const y=(cross?mix(-34,29,travel-reset):edge)-15*Math.sin(Math.PI*reset)}
        <g opacity={cross?ease(t,.37,.39)-ease(t,.935,.981):1-ease(t,.35,.37)}><ChefKnife transform="translate({x} {y}) rotate({cross?-104:i?180:0}) scale(.60) translate(48 22)"/></g>
      {/if}
    </g>
  {/each}
{/snippet}

{#snippet mash()}
  {@const tilt=ease(p,.035,.15)-ease(p,.39,.49)}
  {@const out=ease(p,.39,.51)}
  {@const rad=52*tilt*Math.PI/180}
  {@const time=4*part(p,.415,.94)}
  {@const n=Math.min(3,Math.floor(time))}
  {@const f=time-n}
  {@const press=ease(f,.04,.32)-ease(f,.64,.91)}
  {@const blended=(n+ease(f,.23,.64))/4}
  <g transform="translate(160 126)">{@render bowl()}</g>
  <g transform="translate(160 121)">
    {#if blended<1}<g opacity={1-blended} transform="scale({1.35+.44*blended} {1.32-.46*blended})">{@render butter()}</g>{/if}
    {#if blended>0}<g opacity={Math.min(1,blended*3.3)} transform="scale({1.06+.60*blended} {1.08+.12*blended-.08*press})">{@render softButter(0)}</g>{/if}
  </g>
  {#if out<1}<g transform="translate({125-45*out} {63-43*out}) rotate({52*tilt}) translate(-28 0)" opacity={1-out}>{@render prepBowl()}</g>{/if}
  {#each flecks as b (b.i)}
    {@const at=.13+.165*b.i/32}
    {@const fall=part(p,at,at+.10)}
    {@const slide=ease(p,at-.09,at)}
    {@const dx=(-28+b.x*17)*(1-slide)}
    {@const dy=(b.y*4-2)*(1-slide)}
    {@const x=mix(125+dx*Math.cos(rad)-dy*Math.sin(rad),mix(b.i%3?142:172,160,blended)+b.x*mix(10,32,blended),fall)}
    {@const y=mix(63+dx*Math.sin(rad)+dy*Math.cos(rad),mix(119,119,blended)+b.y*(5+4*blended),fall*fall)}
    <path d="m-2 -1.1 2.8 -1.4 1.8 1.4 -.8 2 -3.2 .4Z" transform="translate({x} {y}) rotate({b.angle+47*blended})" stroke-width=".6" stroke={b.i%3?'#963e28':'#bca77d'} fill={b.i%3?'#d85c3b':'#f6e5bb'}/>
  {/each}
  {#if p>.38 && p<.99}<g transform="translate({143+n*7+18*ease(f,.32,.64)} {114-19*(1-press)-23*ease(p,.94,.99)}) rotate({-24+17*press}) scale(1.05)" opacity={ease(p,.38,.42)-ease(p,.94,.99)}>{@render fork()}</g>{/if}
{/snippet}

{#snippet tomatoes()}
  {@render board()}
  <defs><g id="{id}-tomato">{@render tomato(0)}</g></defs>
  {#each fruit as pos,i (pos)}
    {@const time=3*part(p*3-i,.025,.94)}
    {@const n=Math.min(2,Math.floor(time))}
    {@const f=time-n}
    {@const rowsApart=ease(time,.65,.90)}
    {@const cutY=1-i}
    <g transform="translate({pos[0]} {pos[1]}) rotate({pos[2]}) scale({pos[3]})">
      {#each sides as sign,r (sign)}
        {@const yGap=sign*5*rowsApart}
        {@const cutX=r===0?-8+3*i:7-3*i}
        {@const split=ease(time,1+r+.65,1+r+.91)}
        {#each sides as dir,c (dir)}
          <clipPath id="{id}-segment{i}{r}{c}"><rect x={c===0?-34:cutX} y={r===0?-29:cutY} width={c===0?cutX+34:35-cutX} height={r===0?cutY+29:28-cutY}/></clipPath>
          <g transform="translate({dir*(7+i)*split} {yGap+sign*split*1.8}) rotate({dir*8*split} {c===0?-13:12} {r===0?-10:11})">
            <g clip-path="url(#{id}-segment{i}{r}{c})">
              <use href="#{id}-tomato"/>
              <g opacity={rowsApart}>
                <path d="M-24 {cutY} Q-19 {cutY+sign*6} -9 {cutY+sign*4} T9 {cutY+sign*4} Q22 {cutY+sign*6} 29 {cutY}Z" fill="#ed8e66" stroke="#c55d40" stroke-width="1"/>
                <path d="M-17 {cutY+sign*2}l2 .35m7 -.2 2 .3 m12 -.2 1.6 .1m8 -.6 1.4 .3" stroke="#ffdfa0" stroke-width="1.6"/>
              </g>
              <path d="M{cutX} {r===0?-17:cutY+2}q{dir*5} 8 0 16" stroke="#f4a176" stroke-width="3.3" fill="none" opacity={split}/>
            </g>
          </g>
        {/each}
      {/each}
      {#if p*3>=i && p*3<i+1}
        {@const travel=part(f,.10,.65)}
        {@const lift=1-ease(f,0,.10)+ease(f,.66,.92)}
        {@const x=n===0?mix(-32,33,travel):n===1?-8+3*i:7-3*i}
        {@const y=n===0?cutY:n===1?mix(-30,cutY-5,travel):mix(cutY+5,29,travel)}
        <g opacity={1-ease(f,.81,.97)}><ChefKnife transform="translate({x} {y-16*lift}) rotate({n===0?180:-105}) scale(.53) translate(48 22)"/></g>
      {/if}
    </g>
  {/each}
{/snippet}

{#if step===3}{@render chilliAndGarlic()}{:else if step===4}{@render mash()}{:else if step===8}{@render tomatoes()}{:else if step===9}{@render onionAndMint()}{/if}
