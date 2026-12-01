<svelte:options namespace="svg" />

<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { feeder, transfer } from './PotatoSaladFood.svelte';
  import { oilMeasure } from './BakedWhiteSausageWithSauerkrautFood.svelte';
  import { thermometer } from './ChickenCouscousTools.svelte';
  import { lid, cupPour } from './OssobucoFood.svelte';
  import { timer } from './PadThai.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { cube } from './BeefStewFood.svelte';
  import { mix, part, ease, spoon } from './ZucchiniKitchen.svelte';
  import { beef, sizeOf, beefY, base, aromatics, braise, ripple, vapour, seasonings, potatoes, surfaceY, sauceColor } from './BeefMechadoFood.svelte';

  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=Array.from({length:24},(_,i)=>i);
</script>

{#snippet cover(open:number,fog:number)}
  {#if open<1}
    <g transform="translate({160+19*open} {94-45*open}) rotate({-8*open}) scale({1-.18*open})" opacity={1-ease(open,.52,.97)}>
      {@render lid()}
      {#each [-51,-22,14,47] as x,i (x)}<path d="M{x} {-3-i%2*4}q-5 5 -1 7q5 1 1-7Z" opacity={.66*fog} fill="#deba96" stroke="#9b6551" stroke-width=".7"/>{/each}
    </g>
  {/if}
{/snippet}

{#snippet tipBowl(t:number)}
  <g opacity={1-ease(t,.84,.99)} transform="translate({-12*ease(t,.84,1)} {-8*ease(t,.84,1)})">{@render feeder(Math.min(t,.84))}</g>
{/snippet}

{#snippet stir(t:number)}
  {@const reach=ease(t,0,.13)-ease(t,.86,1)}
  {@const theta=part(t,.13,.86)*Math.PI*4}
  {#if t>0 && t<1}<g opacity={Math.min(1,reach*4)}><WoodenSpoon x={158+54*Math.sin(theta)} y={91+9*Math.cos(theta)-38*(1-reach)} angle={33+13*Math.sin(theta)}/></g>{/if}
{/snippet}

{#snippet pour(t:number,x:number,y:number,tx:number,ty:number,color:string,level:number,size:number)}
  {#if t>0 && t<1}<g opacity={ease(t,0,.07)-ease(t,.92,1)}>{@render cupPour(t,x,y,tx,ty,color,level,size)}</g>{/if}
{/snippet}

{#snippet spice(t:number,salt:boolean)}
  {@const tip=ease(t,.06,.33)-ease(t,.74,.96)}
  {#if t>0 && t<1}
    <g opacity={ease(t,0,.09)-ease(t,.88,1)}>
      {#if salt}{@render shaker(171,false,t)}
      {:else}<g transform="translate(147 {66-6*(1-tip)}) rotate({-41*tip}) scale(.79)">{@render spoon()}
        <ellipse rx={10*(1-ease(t,.30,.72))} ry={4.5*(1-ease(t,.30,.72))} fill="#56463a" stroke="none"/>
      </g>{/if}
      {#each grains as i (i)}
        {@const f=part(t,.29+i*.014,.46+i*.015)}
        {#if f>0 && f<1}<ellipse cx={mix(salt?171+5*Math.sin(t*7*Math.PI):141,114+i*31%93,f)} cy={mix(salt?63:68,86+i*11%18,f*f)} rx={salt?1.4:1.26} ry={salt?1:.86} fill={salt?'#fff5d9':'#493d32'} stroke="none"/>{/if}
      {/each}
    </g>
  {/if}
{/snippet}

{#if step===4}
  {@const measures=3*part(p,.015,.71)}
  {@const n=Math.min(2,Math.floor(measures))}
  {@const phase=measures-n}
  {@const oil=(n+ease(phase,.65,.83))/3}
  {@const hot=ease(p,.58,.94)}
  {@render burner(160,181,.74*ease(p,.06,.36))}{@render base(oil)}
  {#if measures<3}<g transform="translate(157 {94+20*(1-ease(phase,.33,.54))}) scale(.78) translate(-157 -94)">{@render oilMeasure(phase,157,94)}</g>{/if}
  <g opacity={hot} fill="none" stroke="#fff0ad" stroke-width="2"><path d="M101 95q10 -4 20 -2t18 -3 M171 102q7 -3 13 -2t13 -3"/></g>
{:else if step===5}
  {@const add=part(p,.015,.49)}
  {@const move=part(p,.43,.98)}
  {@render burner(160,181,.74)}{@render base(1)}
  {#if add<1}{@render tipBowl(add)}{/if}
  {@render aromatics(add,ease(p,.40,.91),move*4*Math.PI)}
  {@render stir(move)}{@render vapour(p,.43*ease(p,.30,.76))}
{:else if step===6}
  {@const add=part(p,.015,.40)}
  {@const turn=part(p,.41,.92)}
  {@render burner(160,181,.74)}{@render base(1)}{@render aromatics(1,1)}
  {#if add<1}{@render tipBowl(add)}{/if}
  {#each beef as xy,i (xy)}
    {@const index=(xy[0]-93)/124}
    {@const roll=ease(turn,.40*index,.40*index+.095)+ease(turn,.50+.39*(1-index),.60+.39*(1-index))}
    <g transform={transfer(add,i,beef.length,xy[0],beefY(i,0),(i%3-1)*8,sizeOf(i))}>
      <g transform="translate(0 {-4*Math.abs(Math.sin(Math.PI*roll))}) rotate({58*Math.sin(Math.PI*roll)})">{@render cube(.4*roll)}</g>
    </g>
  {/each}
  {#if p>.38 && p<.98}
    {@const sweep=turn<.5?part(turn,0,.5):1-part(turn,.5,1)}
    {@const reach=ease(p,.38,.43)-ease(p,.92,.98)}
    <g opacity={reach}><WoodenSpoon x={92+126*sweep} y={94+5*Math.sin(turn*2*Math.PI)-24*(1-reach)} angle={32-12*Math.sin(turn*2*Math.PI)}/></g>
  {/if}
  {#if p>.39}<g opacity={ease(p,.39,.45)}>{@render timer('3 min',turn)}</g>{/if}{@render vapour(p,.48)}
{:else if step===7}
  {@const tomato=part(p,.005,.40)}
  {@const water=part(p,.37,.73)}
  {@const red=ease(tomato,.24,.8)}
  {@const level=.32*red+.66*ease(water,.24,.8)}
  {@const boil=ease(p,.64,.94)}
  {@render burner(160,181,.74+.23*boil)}{@render braise(red,level,0)}
  {@render pour(tomato,139,60,130,97,'#c94b34',1,.84)}
  {@render pour(water,202,60,177,96,'#a8cdd0',1,.86)}
  {@render ripple(p*1.6,level,boil)}{@render vapour(p,.43+.57*boil)}
{:else if step===8}
  {@const open=1-ease(p,.02,.17)+ease(p,.45,.56)-ease(p,.74,.86)}
  {@const topUp=part(p,.54,.75)}
  {@const cook=ease(p,.12,.95)}
  {@const level=.98-.56*ease(p,.16,.50)+.41*ease(topUp,.23,.80)}
  {@render burner(160,181,.97-.56*ease(p,.03,.20))}{@render braise(1,level,.68*cook)}
  {@render ripple(p,level,(.44+.5*(1-cook))*open)}{@render vapour(p,.77*open)}
  {@render cover(open,cook)}
  {#if open<1}<g transform="translate(79 75) scale(.6 .77) translate(-157 -73)">{@render vapour(p,.75*(1-open))}</g>{/if}
  {@render pour(topUp,202,50,183,94,'#a8cdd0',.6,.68)}
  <g transform="translate(-4 0) scale(.94)">{@render timer('1–2 h',cook)}</g>
{:else if step===9}
  {@const open=ease(p,.025,.32)}
  {@const lift=ease(p,.37,.55)}
  {@const reach=ease(p,.27,.37)}
  {@const x=beef[9][0]}
  {@const y=beefY(9,.83)-18*lift}
  {@const probe=.68+.23*part(p,.54,.91)}
  {@render burner(160,181,.41)}{@render braise(1,.83,.68,0,0,lift>0?9:-1)}
  {@render ripple(p,.83,.39*open)}{@render vapour(p,.69*open)}
  {#if reach>0}<g opacity={reach}><WoodenSpoon x={x-23*(1-reach)} y={y+11} angle={-54}/></g>{/if}
  {#if lift>0}<g transform="translate({x} {y}) rotate(-8) scale({sizeOf(9)+.17*lift})">{@render cube(.936,.664*(1-lift))}</g>{/if}
  {@render cover(open,.9)}
  <g transform="translate({x-171} {y+1-134+28*(1-ease(probe,.68,.84))})">{@render thermometer(probe,'63°C')}</g>
{:else if step===11}
  {@const add=part(p,.005,.31)}
  {@const sauce=part(p,.29,.51)}
  {@const pepper=part(p,.485,.662)}
  {@const salt=part(p,.64,.785)}
  {@const mixIn=part(p,.74,.98)}
  {@const color=ease(sauce,.24,.80)}
  {@const theta=4*Math.PI*mixIn}
  {@render burner(160,181,.41)}{@render braise(1,.83+.14*color,.68,color,theta)}
  {#if add<1}{@render tipBowl(add)}{/if}
  {@render seasonings(add,theta,ease(pepper,.43,.81))}
  {#if sauce>0 && mixIn<1}
    <path d="M172 94q-9 -6 -20 -1q-8 5 4 7q13 2 24 -4" fill="none" stroke="#543326" stroke-width={5*color} opacity={.88*(1-mixIn)}/>
  {/if}
  {@render pour(sauce,197,60,172,94,'#513428',.25,.84)}
  {@render spice(pepper,false)}{@render spice(salt,true)}{@render stir(mixIn)}{@render vapour(p,.53)}
{:else if step===12}
  {@const reduction=ease(p,.05,.80)}
  {@const level=.97-.46*reduction}
  {@const drag=ease(p,.65,.84)}
  {@const lift=ease(p,.84,.97)}
  {@render burner(160,181,.41)}{@render braise(1,level,.68+.32*reduction,1)}{@render seasonings(1)}
  {@render ripple(p,level,.78-.28*reduction)}{@render vapour(p,.93-.21*reduction)}
  {#if p>.55}
    {@const dip=ease(p,.55,.65)}
    {@const x=136+40*drag}
    {@const y=surfaceY(level)-29*(1-dip)-23*lift}
    <g opacity={dip}>
      <path d="M136 {surfaceY(level)}q{17*drag} {4*drag} {40*drag} 0" fill="none" stroke="#804327" stroke-width={3*(1-.65*lift)}/>
      <WoodenSpoon {x} {y} angle={32-8*lift}/>
      <path d="M-7 -2q7 4 13 -2q-1 7 -6 7q-6 0 -7 -5Z" transform="translate({x} {y}) rotate({32-8*lift})" fill={sauceColor(1,1)} opacity={drag} stroke="none"/>
      {#if lift>0}<path d="M{x-2} {y+5}q-1 6 -1 {3+6*Math.sin(lift*Math.PI)}" fill="none" stroke={sauceColor(1,1)} stroke-width="2.5"/>{/if}
    </g>
  {/if}
{:else if step===15}
  {@const add=part(p,.015,.51)}
  {@const cook=ease(p,.45,.93)}
  {@render burner(160,181,.41)}{@render braise(1,.51,1,1)}
  {#if add<1}{@render tipBowl(add)}{/if}
  {@render potatoes(add,cook)}{@render seasonings(1)}{@render ripple(p,.51,.44+.32*cook)}{@render vapour(p,.72+.18*cook)}
{/if}
