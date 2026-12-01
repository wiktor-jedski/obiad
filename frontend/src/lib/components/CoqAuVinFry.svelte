<svelte:options namespace="svg" />
<script lang="ts">
  import Skillet from './Skillet.svelte';
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { casserole, oil, fond } from './BeefBourguignonFood.svelte';
  import { towel } from './RatatouilleFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { slotted } from './BeefStewTools.svelte';
  import { clock } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { bubbling, vapour } from './BeefPumpkinStewFood.svelte';
  import { part, ease, mix } from './ZucchiniKitchen.svelte';
  import { chicken, joints, bacon, shallots, caps, mushroom, piece } from './CoqAuVinFood.svelte';
  let {step,progress:p,id}:{step:number;progress:number;id:string}=$props();
  const px=110,py=110,k=.71;
  const searSites=[[-32,-9],[38,-8],[-44,9],[26,10]];
  const trayOffsetX=(j:number,size:number)=>size===6?(j%3-1)*11+(j>2?2:0):(j%2-.5)*13+(j>1?3:0);
  const trayOffsetY=(j:number,size:number)=>((size===6?Math.floor(j/3):Math.floor(j/2))-.5)*8+(j%2);
</script>

{#snippet pan(shake:number,heat:number,oilLevel:number,crust:number,nonstick=false)}
  <g transform="translate({px} {py}) scale({k})">
    {@render burner(0,nonstick?59:84,heat)}
    <g transform="translate({shake} {-Math.abs(shake)*.22}) rotate({shake*.35})">
      {#if nonstick}<g transform="translate(-146 -120)"><Skillet /></g>
      {:else}<g transform="translate(-160 -93)">{@render casserole(-1,'#776149')}</g>{/if}
      {@render oil(oilLevel)}{@render fond(crust)}
    </g>
  </g>
{/snippet}
{#snippet saute()}
  {@const onion=step===4}
  {@const fungi=step===17}
  {@const items=onion?shallots:fungi?caps:bacon}
  {@const batches=3}
  {@const batchSize=Math.ceil(items.length/batches)}
  {@const start=onion?.04:.19}
  {@const shaking=onion?Math.sin(part(p,.31,.64)*Math.PI*8)*7:0}
  {@const wave=part(p,.31,.63)*Math.PI*4}
  {@const toast=ease(p,.34,.64)}
  {@const destX=243}
  {@const destY=147}
  {@const stir=ease(p,.34,.41)-ease(p,.57,.65)}
  {@const lifts=3*part(p,.66,.97)}
  {@render pan(shaking,.88*(fungi?1-ease(p,.85,.98):1),onion?.69:ease(p,.031,.13)*(fungi?.72:.57),onion?.28:0, fungi)}
  <g transform="translate({px} {py}) scale({k})">{@render bubbling(p,.30*ease(p,start,start+.11)*(1-ease(p,.74,.96)))}</g>
  <g transform="translate({destX} {destY}) scale(.78 1)">{@render plate()}{#if !fungi}<g transform="scale(1.02 .70)">{@render towel(onion?.8:ease(p,.74,.97))}</g>{/if}</g>
  {#if onion}{#each bacon as b,i (b)}<g transform="translate({destX+(Math.floor(i/6)-1)*28+trayOffsetX(i%6,6)} {destY+6+trayOffsetY(i%6,6)}) rotate({(i%4-1.5)*16}) scale(.74)">{@render piece('bacon',i,1)}</g>{/each}{/if}
  {#if !onion && p<.18}<g transform="translate({px} {py}) scale(.83) translate(-159 -120)">{@render oilBottle(.305*part(p,0,.18))}</g>{/if}
  {@const tipped=ease(p,start,start+.10)-ease(p,start+.17,start+.23)}
  {@const away=ease(p,start+.17,start+.24)}
  {#if away<1}<g transform="translate({206-39*tipped+65*away} {55+7*tipped-20*away}) rotate({-24*tipped}) scale(.68 .83)" opacity={1-away}>{@render plate()}</g>{/if}
  {#each [0,1,2] as b (b)}
    {@const f=lifts-b}
    {@const gather=ease(f,.06,.23)}
    {@const transit=ease(f,.28,.84)}
    {@const settle=ease(f,.85,.98)}
    {@const x0=px+(b-1)*23}
    {@const y0=py+(b%2?7:-3)}
    {@const tx=destX+(b-1)*28}
    {@const ty=destY+(onion?-6:fungi?0:6)}
    {@const sx=mix(x0,tx,transit)}
    {@const sy=mix(y0,ty,transit)-41*Math.sin(Math.PI*transit)}
    {#if f>0 && f<1}<g transform="translate({sx} {sy+3}) rotate({-16*settle}) scale(.82)" opacity={ease(f,.01,.07)-ease(f,.92,1)}>{@render slotted()}</g>{/if}
    {#each items.slice(b*batchSize,(b+1)*batchSize) as a,j (a)}
      {@const i=b*batchSize+j}
      {@const enter=ease(p,start+.045+i*.002,start+.14+i*.002)}
      {@const baseX=px+k*(a[0]+shaking+(!onion?Math.sin(wave)*stir*8:0))}
      {@const baseY=py+k*(a[1]-Math.abs(shaking)*.22+shaking*.006*a[0])}
      {@const dx=(j%3-1)*8}
      {@const dy=(Math.floor(j/3)-.45)*5}
      {@const x=mix(mix(206-39*tipped+.62*a[0],baseX,enter),sx+dx,gather)}
      {@const y=mix(55+7*tipped+.60*a[1]-.23*a[0]*tipped,baseY,enter)-8*Math.sin(Math.PI*enter)}
      <g transform="translate({mix(x,tx+trayOffsetX(j,batchSize),settle)} {mix(mix(y,sy+dy,gather),ty+trayOffsetY(j,batchSize),settle)}) rotate({(i%4-1.5)*16+17*shaking+stir*Math.sin(wave+i)*14}) scale({fungi?.82:.74})">
        {#if fungi}{@render mushroom(!!a[2],toast)}{:else}{@render piece(onion?'shallot':'bacon',i,toast)}{/if}
      </g>
    {/each}
  {/each}
  {#if !onion && stir>0}<g opacity={stir}><WoodenSpoon x={px+36*Math.sin(wave)} y={py+7*Math.cos(wave)-24*(1-stir)} angle={22+16*Math.sin(wave)}/></g>{/if}
  {#if onion && p>.31 && p<.66}{@render clock(50,49,'5–8 min',part(p,.31,.64))}{/if}
  {#if fungi && p>.96}<g transform="translate({destX} {destY-11}) scale(.66)">{@render vapour(p,.50*ease(p,.96,1))}</g>{/if}
{/snippet}

{#snippet batches()}
  {@const time=2*part(p,.15,.98)}
  {@const phase=time-Math.min(1,Math.floor(time))}
  {@render pan(0,.92,.72*ease(p,.04,.12),.66*ease(time,.39,1.8))}
  <g transform="translate(242 54) scale(.81 .95)">{@render plate()}</g>
  <g transform="translate(241 147) scale(.82 1.02)">{@render plate()}
    {#if time>.77}<ellipse rx={46*ease(time,.77,1.94)} ry={11*ease(time,.77,1.94)} fill="#a16f4a" stroke="#ad825e" stroke-width="1"/>{/if}
  </g>
  {#if p<.15}<g transform="translate({px} {py}) scale(.82) translate(-159 -120)">{@render oilBottle(.305*part(p,0,.15))}</g>{/if}
  {#each joints as a,i (a)}
    {@const batch=Math.floor(i/4)}
    {@const j=i%4}
    {@const f=time-batch}
    {@const load=ease(f,j*.053,j*.053+.052)}
    {@const turn=2*part(f,.27,.68)}
    {@const move=ease(f,.72+j*.066,.78+j*.066)}
    {@const on=Math.floor(turn)%2}
    {@const flip=on?1-ease(turn-1,.16+j*.16,.31+j*.16):turn<1?ease(turn,.16+j*.16,.31+j*.16):0}
    {@const grasp=(turn%1>.10+j*.16 && turn%1<.35+j*.16 && turn<2 && turn>0)}
    {@const xp=px+k*searSites[j][0]}
    {@const yp=py+k*searSites[j][1]}
    {@const x=mix(mix(241+a[0]*.74,xp,load),241+a[0]*.75,move)}
    {@const y=mix(mix(54+a[1]*.69,yp,load)-28*Math.sin(Math.PI*load),147+a[1]*.73,move)-36*Math.sin(Math.PI*move)-7*Math.sin(Math.PI*flip)}
    <g transform="translate({x} {y}) rotate({a[2]}) scale(.72 {.72*(1-.83*Math.sin(Math.PI*flip))})">{@render chicken(id,i,ease(f,.30,.70),0,flip)}</g>
    {#if (load>0 && load<1) || (move>0 && move<1) || grasp}<g transform="translate({x+2} {y-2}) scale(-.65 .65)">{@render tongs(.13)}</g>{/if}
  {/each}
  {#if phase>.23 && phase<.71}{@render clock(49,44,'5–8 min',part(phase,.23,.71))}{/if}
{/snippet}
{#if step===7}{@render batches()}{:else}{@render saute()}{/if}
