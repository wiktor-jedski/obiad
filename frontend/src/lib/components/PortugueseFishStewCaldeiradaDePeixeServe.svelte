<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenLadle from './KitchenLadle.svelte';
  import { bowl, ease, part, mix } from './ZucchiniKitchen.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { piece } from './BelgianStoempFood.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { codBite, seaBite } from './PortugueseFishStewCaldeiradaDePeixeFood.svelte';
  import { fish, toppings } from './PortugueseFishStewCaldeiradaDePeixeCatch.svelte';
  import { toast } from './PortugueseFishStewCaldeiradaDePeixeToast.svelte';
  let {layout,serving}:{layout:number;serving:number}=$props();
  type Food='cod'|'clam'|'prawn'|'mussel'|'squid';
  const loads:{kind:Food;batch:number;x:number;y:number;tx:number;ty:number}[]=[
    {kind:'cod',batch:0,x:fish[1][0],y:fish[1][1],tx:201,ty:132},
    {kind:'clam',batch:0,x:toppings[4].x,y:toppings[4].y,tx:228,ty:129},
    {kind:'prawn',batch:1,x:toppings[3].x,y:toppings[3].y,tx:250,ty:139},
    {kind:'squid',batch:2,x:toppings[0].x,y:toppings[0].y,tx:209,ty:144},
    {kind:'mussel',batch:2,x:toppings[6].x,y:toppings[6].y,tx:181,ty:140}
  ];
  const grabs=[[138,105],[186,129],[94,122]];
  const ends=[[210,134],[234,140],[186,140]];
  const leaves=[[[193,134],[213,131],[223,138]],[[243,146],[258,135],[265,140]],[[178,139],[195,145],[209,142]]];
  const red='#c46a42';
  const volume=$derived((ease(serving,.67,.85)+ease(serving,1.67,1.85)+ease(serving,2.67,2.85))/3);
  function movement(batch:number){
    const f=part(serving,batch,batch+1), reach=ease(f,.045,.22),travel=ease(f,.29,.62);
    const sx=85+(grabs[batch][0]-146)*.70,sy=83+(grabs[batch][1]-120)*.70;
    return {f,travel,release:ease(f,.69,.86),x:mix(sx,ends[batch][0],travel),y:mix(sy-22*(1-reach),114,travel)-25*Math.sin(Math.PI*travel)-19*ease(f,.85,.98)};
  }
</script>

<g transform="translate({93*(1-layout)} {25*(1-layout)})" opacity={layout}>
  <g transform="translate(220 139) scale(1.13 .98)">{@render bowl()}</g>
  {#if volume>0}
    <ellipse cx={mix(210,220,volume)} cy="139" rx={72*Math.sqrt(volume)} ry={13.7*Math.sqrt(volume)} fill={red} stroke="#aa523a" stroke-width="1.3"/>
    <path d="M174 141q8 4 22 4m34 -13q15 -.5 23 3" fill="none" stroke="#e9a365" stroke-width="1.8" opacity={volume}/>
  {/if}
</g>
<g transform="translate({-125*(1-layout)} {14*(1-layout)})" opacity={layout}>
  <g transform="translate(81 151) scale(.72 .92)">{@render plate()}</g>
  {#each [0,1] as i (i)}<g transform="translate({63+36*i} {149-4*i}) rotate({-27+6*i}) scale(.59 .82)">{@render toast(1)}</g>{/each}
</g>

{#each grabs as _,batch (batch)}
  {@const m=movement(batch)}
  {@const tip=ease(m.f,.61,.72)-ease(m.f,.83,.94)}
  {@const head=ease(m.f,.65,.71)}
  {@const tail=ease(m.f,.80,.85)}
  {#if serving>batch && serving<batch+1}
    {#if head>tail}<path d="M{m.x+9} {m.y+3}q5 9 2 {ends[batch][1]-m.y-2}" fill="none" stroke={red} stroke-width="4.3" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
    <g transform="translate({m.x} {m.y}) rotate({34*tip}) scale(.90) translate(11 1)" opacity={ease(m.f,0,.07)-ease(m.f,.88,.99)}><KitchenLadle full={ease(m.f,.19,.28)-ease(m.f,.66,.83)} liquid={red}/></g>
  {/if}
  {#if m.f>.24}
    {#each loads as bite,i (bite.kind)}
      {#if bite.batch===batch}
        {@const gather=ease(m.f,.24,.34)}
        {@const x=mix(mix(85+(bite.x-146)*.70,m.x+(i%2?-4:3),gather),bite.tx,m.release)}
        {@const y=mix(mix(83+(bite.y-120)*.70,m.y-2,gather),bite.ty,m.release*m.release)}
        <g transform="translate({x} {y}) rotate({(i%2?7:-9)*m.release}) scale({mix(.56,.82,m.release)})">
          {#if bite.kind==='cod'}{@render codBite(1,1)}{:else}{@render seaBite(bite.kind,1)}{/if}
        </g>
      {/if}
    {/each}
    <g transform="translate({mix(m.x-4,ends[batch][0]+11,m.release)} {mix(m.y+1,ends[batch][1]+3,m.release*m.release)}) scale(.48)">{@render piece(batch)}</g>
    {#each leaves[batch] as leaf,j (leaf)}
      <g transform="translate({mix(m.x-4+4*j,leaf[0],m.release)} {mix(m.y-3,leaf[1],m.release*m.release)}) rotate({25*j-40}) scale(.83)">{@render chopped()}</g>
    {/each}
  {/if}
{/each}
