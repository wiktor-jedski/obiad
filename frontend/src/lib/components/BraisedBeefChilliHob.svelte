<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { steam, plate } from './PierogiFood.svelte';
  import { plum } from './MediterraneanPastaSaladFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { bubbles, stream } from './OssobucoFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { seasoning } from './SeswaaFood.svelte';
  import { tipped, transfer } from './KungPoPrawnsFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { fat, gravy, mince, grains, spices, onion, aromatic, wholeSpices, tomatoes, seasonedBase, joint, sausage, links, solids, wholeJoint } from './BraisedBeefChilliFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const mincedDish={x:148,y:54,r:67,s:.81};
  const spiceDish={x:177,y:54,r:-67,s:.83};
  const sausageDish={x:212,y:65,r:-67,s:.77};
</script>
{#snippet dish(t:number,d:typeof mincedDish)}
  {#if t<1}<g transform={tipped(t,d)} opacity={1-ease(t,.83,1)}>{@render plate()}</g>{/if}
{/snippet}
{#snippet onionsAndSpices(add:number,soft:number,swirl:number,submerge=0)}
  {@const t=part(add,0,.39)}
  {@const s=part(add,.39,1)}
  {@const angle=swirl*Math.PI*2}
  {#if t<1}{@render dish(t,mincedDish)}{/if}
  {#each mince as b (b.i)}
    {@const u=b.x*Math.cos(angle)-b.y*Math.sin(angle)}
    {@const v=b.y*Math.cos(angle)+b.x*Math.sin(angle)}
    {@const g=transfer(t,mincedDish,49*b.x,12*b.y,160+84*u,93+17*v,b.i)}
    <g transform="translate({g.x} {g.y}) rotate({g.turn+b.angle}) scale({1-.33*submerge})" opacity={1-.45*submerge}>{@render onion(b.i,soft)}</g>
  {/each}
  {#if add>=.39}
    {@render dish(s,spiceDish)}
    {#each spices as c,j (c)}
      {#each grains as h (h.i)}
        {@const a=h.i*2.39+j*1.7+angle}
        {@const g=transfer(s,spiceDish,(j-1)*25+7*h.x,-8+h.y*2,160+Math.cos(a)*(29+52*Math.abs(h.x)),94+Math.sin(a)*(5+11*Math.abs(h.y)),j+h.i)}
        <path d={j===2?'M-2.5 0l1.5 -1.7 2 .3L.5 1.6Z':'m-1.6 0 .8 -1.6 1.7 -.3 1.1 1.8 -1.3 1Z'} fill={c} stroke="none" opacity={1-.47*submerge} transform="translate({g.x} {g.y}) rotate({h.angle+g.turn})"/>
      {/each}
    {/each}
    {#each wholeSpices as w (w.i)}
      {@const u=w.x/83}
      {@const v=w.y/17}
      {@const x=160+83*(u*Math.cos(angle)-v*Math.sin(angle))}
      {@const y=94+17*(v*Math.cos(angle)+u*Math.sin(angle))}
      {@const g=transfer(s,spiceDish,w.x*.69,3+.66*w.y,x,y,w.i)}
      <g transform="translate({g.x} {g.y}) rotate({w.a+g.turn+12*Math.sin(angle)}) scale({.88-.2*submerge} {.80-.28*submerge})">{@render aromatic(w.kind)}</g>
    {/each}
  {/if}
{/snippet}
{#snippet stir(t:number)}
  {@const down=ease(t,0,.12)-ease(t,.86,1)}
  {@const a=2*Math.PI*ease(t,.12,.87)}
  {#if down>0}<g opacity={Math.min(1,3*down)}><WoodenSpoon x={160+58*Math.cos(a)+18*(1-down)} y={94+13*Math.sin(a)-45*(1-down)} angle={24+14*Math.cos(a)}/></g>{/if}
{/snippet}
{#snippet liquid(t:number,x:number,y:number,tx:number,color:string,size:number,label:string,unit:string)}
  {@const tip=ease(t,.04,.23)-ease(t,.84,.99)}
  {@const lipY=y-7*(1-tip)}
  {@render stream(x,lipY,tx,94,color,4.7,ease(t,.22,.29)-ease(t,.73,.83))}
  <g transform="translate({x} {lipY}) rotate({-61*tip}) scale({size}) translate(27 25)">
    {@render measuringCup(.80*(1-part(t,.24,.8)),color)}
    <rect x="-15" y="-19" width="22" height="28" rx="2" fill="#eee7d3" stroke="none"/>
    <text x="-4" y="-7" text-anchor="middle" fill="#443d31" stroke="none" font-family="system-ui,sans-serif" font-size="10" font-weight="700">{label}<tspan x="-4" dy="11">{unit}</tspan></text>
  </g>
{/snippet}
{#snippet spoonful(t:number,x:number,sugar:boolean,disperse:number)}
  {@const drop=ease(t,.27,.68)}
  {@const away=ease(t,.72,.99)}
  {#if t<1}<g transform="translate({x+25*away} 59) rotate({12-28*ease(t,.10,.39)}) scale(.83)" opacity={1-away}>{@render spoon()}</g>{/if}
  {#if disperse<1}<g transform="translate({x-6*drop+13*disperse} {mix(56,97,drop*drop)}) scale({.75+.23*drop+disperse} {.8-.29*disperse})" opacity={1-disperse}>
    {#if sugar}<path d="M-12 2q2 -5 5 -5q2 -6 6 -4q5 -3 8 3q4 0 5 5q-8 5 -24 1Z" fill="#775036" stroke="#593f30" stroke-width="1"/>{#each grains as h (h.i)}<circle cx={h.x*9} cy={-1+h.y*3} r=".8" fill="#b28252" stroke="none"/>{/each}
    {:else}<path d="M-12 2q-2 -3 4 -5q4 -1 4 -6q6 1 7 6q8 1 9 5q-2 5 -14 4q-7 0 -10 -4Z" fill="#af3526" stroke="#8a2e25" stroke-width="1"/><path d="M-5 -2q4 -1 5 -3" stroke="#e06a46" fill="none" stroke-width="1.5"/>{/if}
  </g>{/if}
{/snippet}
{#if step===6}
  {@render fat(.74,1,1)}{@render onionsAndSpices(part(p,.03,.95),0,0)}
{:else if step===7}
  {@const cook=ease(p,.08,.91)}
  {@const t=part(p,.025,.97)}
  {@render fat(.77,1,1)}{@render onionsAndSpices(1,cook,ease(t,.12,.87))}
  {@render bubbles(p,160,93,76,15,.52*cook)}{@render stir(t)}<g transform="translate(144 73)">{@render steam(p,cook*.62)}</g>
{:else if step===8}
  {@const salt=part(p,.005,.20)}
  {@const vinegar=part(p,.16,.37)}
  {@const can=part(p,.34,.60)}
  {@const sauce=ease(can,.25,.78)}
  {@const st=part(p,.77,.98)}
  {@const swirl=ease(st,.12,.87)}
  {@const a=swirl*2*Math.PI}
  {@render fat(.71,1,1)}
  {#if vinegar>0}<ellipse cx="156" cy="95" rx={57*ease(vinegar,.22,.80)} ry={11*ease(vinegar,.22,.8)} fill="#60402b" stroke="none"/>{/if}
  {@render gravy(sauce,0,0)}{@render onionsAndSpices(1,1,swirl,sauce)}
  <g opacity={1-.57*sauce}>{@render seasoning(salt,false,135)}{@render seasoning(salt,true,187)}</g>
  {#if vinegar>0 && vinegar<1}<g opacity={ease(vinegar,0,.1)-ease(vinegar,.86,1)}>{@render liquid(vinegar,147,50,157,'#50342a',.83,'3','tbsp')}</g>{/if}
  {#if can>0 && can<1}
    {@const flow=ease(can,.23,.32)-ease(can,.72,.84)}
    {#if flow>0}<path d="M147 52Q153 66 155 94" fill="none" stroke="#c34f33" stroke-width={5.5*flow}/>{/if}
    <g transform="translate(147 52) rotate({90*ease(can,.04,.28)}) scale(.78) translate(-19 0)" opacity={ease(can,0,.08)-ease(can,.85,1)}>{@render openedCan('tomato',1-sauce)}</g>
  {/if}
  {#each tomatoes as q,i (q)}
    {@const ac=.22+i*.078}
    {@const d=part(can,ac,ac+.21)}
    {#if can>ac}<g transform="translate({mix(147,160+q[0]*Math.cos(a)-q[1]*3*Math.sin(a),d)} {mix(52,94+q[1]*Math.cos(a)+q[0]*.2*Math.sin(a),d*d)}) scale(.48 {.48-.11*d}) rotate({q[2]*d})">{@render plum()}</g>{/if}
  {/each}
  {#each [0,1] as i (i)}
    {@const start=.55+i*.134}
    {#if p>=start}{@render spoonful(part(p,start,start+.13),125+i*12,false,swirl)}{/if}
    {#if p>=start+.02}{@render spoonful(part(p,start+.02,start+.15),184+i*12,true,swirl)}{/if}
  {/each}
  {@render stir(st)}
{:else if step===9}
  {@const load=ease(p,.09,.40)}
  {@const shift=ease(p,.44,.55)}
  {@const toss=part(p,.55,.97)}
  {@const x=mix(264,157,load)}
  {@const y=mix(43,88,load)-14*Math.sin(Math.PI*load)}
  {@const grip=ease(p,.015,.09)-ease(p,.40,.48)}
  {@render seasonedBase(.7,0,0)}
  {#if toss<1}<g transform="translate(0 {-11*(1-shift)})">{@render dish(toss,sausageDish)}</g>{/if}
  {#each links as q,i (q)}
    {@const g=transfer(toss,sausageDish,(-40+i*15),7+(i%3)*1.6,160+q[0],93+q[1],i)}
    <g transform="translate({g.x} {g.y-11*(1-shift)}) rotate({q[2]+g.turn}) scale(.88 .78)">{@render sausage(i,1)}</g>
  {/each}
  <g transform="translate({x} {y}) scale(.73 .65)">{@render joint(id,1)}</g>
  {#if grip>0}<g transform="translate({x-4} {y-8*(1-grip)}) scale(-.74 .74) rotate(25)" opacity={Math.min(1,grip*3)}>{@render tongs(1-grip)}</g>{/if}
{:else if step===10}
  {@const pour=part(p,.02,.65)}
  {@const level=ease(pour,.22,.81)}
  {@const simmer=ease(p,.65,.95)}
  {@render seasonedBase(.65+.16*simmer,level,0)}{@render solids()}{@render wholeJoint(id,0)}
  {#if pour<1}<g opacity={1-ease(pour,.85,1)}>{@render liquid(pour,209,46,213,'#81364c',.94,'400','ml')}</g>{/if}
  {@render bubbles(p,160,93,83,17,.83*simmer)}<g transform="translate(173 71)">{@render steam(p,.73*simmer)}</g>
{/if}
