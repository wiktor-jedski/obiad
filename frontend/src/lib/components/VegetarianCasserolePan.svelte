<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { plate } from './PierogiFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { cupPour, bubbles, lid, stream } from './OssobucoFood.svelte';
  import { openedCan } from './ChiliConCarneFood.svelte';
  import { timer } from './PadThai.svelte';
  import { sprig } from './BeefPumpkinStewFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { pan, oil, patch, food, onions, veg, discs, tomatoes, sprigs, lentils, type Piece } from './VegetarianCasseroleFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const seeds=sites(13), spices=['#b4492a','#98703f','#75814f'];
  const deg=Math.PI/180;
  const stir=$derived(step===8?part(p,.40,.91):step===9?part(p,.64,.94):step===10?part(p,.64,.80):step===12?part(p,.38,.76):0);
  const a=$derived(.83*Math.sin(stir*4*Math.PI));
  const soft=$derived(step===8?ease(p,.42,.90):step>8?1:0);
  const cooking=$derived(step===9?ease(p,.64,.94):step>9?1:0);
  const stock=$derived(step===10?part(p,.28,.40):step>10?1:0);
  const simmer=$derived(step===10?ease(p,.77,.94):step===11?.88:step===12?1-.88*ease(p,.09,.3)+.88*ease(p,.65,.82):0);
  const tinTime=(j:number)=>step>10?1:part(p,j*.123,.144+j*.123);
  const size=(q:Piece)=>q.kind==='onion'?.87:q.kind==='lentil'?.55:q.kind==='courgette'?.74:q.kind==='garlic'?.90:.59;
  function surface(x:number,y:number){return {x:160+x*Math.cos(a)-y*4.4*Math.sin(a),y:110+x*Math.sin(a)/4.4+y*Math.cos(a)};}
</script>

<!-- The plate pivots about its near lip; each ingredient slides there before falling. -->
{#snippet tipPlate(group:Piece[], t:number, cooked:number, sign=1)}
  {@const tilt=ease(t,.06,.32)-ease(t,.78,.96)}
  {@const away=ease(t,.80,1)}
  {@const lipX=(sign===1?116:204)-sign*70*away}
  {@const lipY=64-39*away}
  {@const ang=sign*31*tilt*deg}
  {#if t<1}<g transform="translate({lipX} {lipY}) rotate({ang/deg}) translate({-sign*44} 0) scale(.72 .82)" opacity={1-away}>{@render plate()}</g>{/if}
  {#each group as q (q.i)}
    {@const at=.28+.38*(.5-sign*q.x/130)}
    {@const slide=ease(t,at-.16,at)}
    {@const fall=part(t,at,at+.13)}
    {@const dx=(-sign*44+.54*q.x)*(1-slide)}
    {@const dy=(-3+.61*q.y)*(1-slide)}
    {@const s=surface(q.x,q.y)}
    {@const x=mix(lipX+dx*Math.cos(ang)-dy*Math.sin(ang),s.x,fall)}
    {@const y=mix(lipY+dx*Math.sin(ang)+dy*Math.cos(ang),s.y,fall*fall)}
    <g transform="translate({x} {y}) rotate({q.a+(1-fall)*ang/deg+14*a}) scale({size(q)*mix(1.35,1,fall)} {size(q)*mix(1.16,.83,fall)})">
      {@render food(q.kind,q.i,cooked)}
    </g>
  {/each}
{/snippet}

{#snippet seasoning(t:number)}
  {#each spices as color,j (color)}
    {@const f=part(t,j*.285,.405+j*.285)}
    {@const tilt=ease(f,.12,.43)}
    {@const lift=ease(f,.67,1)}
    {@const x=124+j*35}
    {@const s=[.63,.51,.82][j]}
    {#if f>0 && f<1}<g transform="translate({x+29*lift} {66-28*lift}) rotate({-41*tilt}) scale({s})" opacity={1-lift}>
      {@render spoon()}
      {#if f<.60}<path d="M-12 0q1 -6 9 -7q7 -.3 12 4q-5 5 -14 5Z" fill={color} stroke="none" opacity={1-ease(f,.23,.60)}/>{/if}
    </g>{/if}
    {#each seeds as s (s.i)}
      {@const fall=part(f,.29+.022*s.i,.53+.022*s.i)}
      {@const dest=surface(mix(x-160+s.x*9,55*s.x*Math.cos(j)-13*s.y*Math.sin(j),cooking),mix(5*s.y,13*s.y,cooking))}
      {#if fall>0}<g transform="translate({mix(x-6+s.x*3,dest.x,fall)} {mix(66+s.y*2,dest.y,fall*fall)}) rotate({s.angle+j*43})" opacity={1-.43*cooking}>
        {#if j===2}<path d="m-2 -1 q3 -.9 4.5 .6 q-2 2 -4.5 .2Z" fill={color} stroke="none"/>
        {:else}<ellipse rx="1.7" ry="1.1" fill={color} stroke="none"/>{/if}
      </g>{/if}
    {/each}
  {/each}
{/snippet}

{#snippet tin(j:number,t:number)}
  {@const side=j?-1:1}
  {@const tip=ease(t,.04,.32)-ease(t,.81,.97)}
  {@const out=ease(t,.81,1)}
  {@const x=160+side*(-74+34*tip-55*out)}
  {@const y=53-26*out}
  {@const flow=ease(t,.29,.39)-ease(t,.70,.78)}
  {#if out<1}<g transform="translate({x} {y}) scale({side*.9} .9) rotate({110*tip}) translate(-19 0)" opacity={1-out}>{@render openedCan('tomato',1-ease(t,.3,.76))}</g>{/if}
  {@render stream(x,y,x+side*9,110,'#c24e34',6.5,flow)}
  {#each tomatoes as q (q.i)}
    {#if q.i%2===j}
      {@const f=part(t,.32+.029*q.i,.49+.024*q.i)}
      {@const s=surface(q.x,q.y)}
      {#if f>0}<g transform="translate({mix(x,s.x,f)} {mix(y, s.y,f*f)}) rotate({q.a+24*(1-f)}) scale(.6 .46)">{@render food('tomato',q.i,1)}</g>{/if}
    {/if}
  {/each}
{/snippet}

{#snippet cover(open:number)}
  {#if open<1}<g transform="translate({160+23*open} {109-63*open}) rotate({12*open}) scale(.74 .87)" opacity={1-ease(open,.80,1)}>{@render lid()}</g>{/if}
{/snippet}
{#snippet herbsIn(t:number)}
  {@const down=ease(t,.06,.70)}
  {@const settle=ease(t,.70,.96)}
  {@const release=ease(t,.71,.88)}
  {#each sprigs as h,i (h)}
    {@const dest=surface(h[0],h[1])}
    <g transform="translate({mix(161+(i?6:-6),dest.x,settle)} {mix(50+i*3,107+i*3,down)+settle*(dest.y-107-i*3)}) rotate({mix(-39+i*63,h[2]+a*16,settle)}) scale(.91)">{@render sprig(ease(p,.80,.96))}</g>
  {/each}
  {#if release<1}<g transform="translate({mix(162,160,down)+36*release} {mix(50,108,down)-37*release}) scale(.70)" opacity={1-release}>{@render tongs(.1+release)}</g>{/if}
{/snippet}
{#snippet discard()}
  <g transform="translate(272 146) scale(.49 .62)">{@render plate()}</g>
  {#each sprigs as h,i (h)}
    {@const t=part(p,.17+i*.34,.50+i*.34)}
    {@const lower=ease(t,.015,.19)}
    {@const grip=ease(t,.16,.28)}
    {@const carry=ease(t,.27,.68)}
    {@const release=ease(t,.70,.82)}
    {@const leave=ease(t,.80,.98)}
    {@const x=mix(160+h[0],268+8*i,carry)}
    {@const y=mix(110+h[1],141+i*9,carry)-42*Math.sin(Math.PI*carry)}
    <g transform="translate({x} {y}) rotate({mix(h[2],i?-9:9,carry)}) scale(.91)">{@render sprig(1)}</g>
    {#if t>0 && leave<1}<g transform="translate({x+16*(1-lower)+20*leave} {y-42*(1-lower)-33*leave}) scale(.72)" opacity={1-leave}>{@render tongs(1-grip+release)}</g>{/if}
  {/each}
{/snippet}
{#snippet spoonStir()}
  {@const dip=ease(stir,0,.10)-ease(stir,.88,1)}
  {@const arc=part(stir,.08,.91)*4*Math.PI}
  {#if dip>0}<g opacity={Math.min(1,dip*3)}><WoodenSpoon x={160+43*Math.sin(arc)+24*(1-dip)} y={112+9*Math.cos(arc)-49*(1-dip)} angle={24+15*Math.sin(arc)}/></g>{/if}
{/snippet}

{@render pan(step===7?.68*ease(p,.025,.40):step===8?.68-.32*ease(p,.02,.15):.36)}
{#if step===7}
  {@const measured=ease(p,.075,.29)}
  {@const emptied=ease(p,.49,.70)}
  {@const tilt=ease(p,.36,.53)-ease(p,.69,.79)}
  {@const leave=ease(p,.74,.92)}
  {@const flow=ease(p,.45,.53)-ease(p,.66,.72)}
  {@render oil(ease(p,.50,.82))}
  <g transform="translate({154+60*leave} {74-44*leave}) rotate({-38*tilt}) scale(.98)" opacity={1-leave}>
    {@render spoon()}
    {#if measured>0}<ellipse cx="-2" rx={10.8*measured*(1-emptied)} ry={3.1*measured*(1-emptied)} fill="#d5b349" stroke="none"/>{/if}
  </g>
  {@render stream(145,79,160,110,'#dbbc58',3.3,flow)}
  {#if p<.35}<g transform="translate(152 74) scale(.74) translate(-159 -120)">{@render oilBottle(.30*part(p,0,.35))}</g>{/if}
  <g opacity={ease(p,.68,.94)} stroke="#fae9a1" fill="none" stroke-width="1.4"><path d="M121 111q12 -4 23 -4 M169 116q12 .5 20 -2" transform="translate({2*Math.sin(p*15)} 0)"/></g>
{:else}
  {@render oil(1)}
  {#if step>=10}
    {@const amount=step===10?.55*ease(tinTime(0),.40,.75)+.32*ease(tinTime(1),.40,.75)+.13*stock:1}
    <g transform="translate({-31*(1-Math.sqrt(amount))} 0)">{@render patch(amount,step===10?ease(p,.74,.97):1)}</g>
  {/if}
  {@render tipPlate(onions,step===8?part(p,.08,.45):1,soft)}
  {#if step>=9}
    {@render tipPlate(veg,step===9?part(p,0,.39):1,cooking)}
    {@render seasoning(step===9?part(p,.34,.66):1)}
  {/if}
  {#if step>=10}
    {@render tin(0,tinTime(0))}{@render tin(1,tinTime(1))}
    {#if step===10 && p>.248 && p<.415}
      {@const t=part(p,.248,.415)}
      <g opacity={ease(t,0,.09)-ease(t,.86,1)}>{@render cupPour(t,177,49,167,110,'#d7b462',1,.84)}</g>
    {/if}
    {#if step>10 || p>=.39}
      {@const t=step===10?part(p,.39,.557):1}
      {@render tipPlate(discs,t,step===10?ease(p,.80,.95):1,-1)}
    {/if}
    {#if step===10 && p>=.538}{@render herbsIn(part(p,.538,.645))}{/if}
    {#if step===11}{@render discard()}{/if}
    {#if step===12}{@render tipPlate(lentils,part(p,.02,.43),1,-1)}{/if}
    {#if simmer>0}{@render bubbles(p,160,110,61,13,.52*simmer)}{/if}
  {/if}
  {@render spoonStir()}
  {#if step===8 || step===9 || step===12}
    {@const start=step===8?.46:step===9?.68:.71}
    {#if p>start}<g transform="translate(217 0)" opacity={ease(p,start,start+.08)}>{@render timer(step===8?'5–10 min':'5 min',part(p,start,.98))}</g>{/if}
  {/if}
  {#if step===10}
    {@render cover(1-ease(p,.79,.875))}
    {#if p>.86}<g transform="translate(217 0)" opacity={ease(p,.86,.92)}>{@render timer('20–25 min',part(p,.86,.99))}</g>{/if}
  {:else if step===11}{@render cover(ease(p,.02,.19))}{/if}
  {#if simmer>0}<g opacity={.55*simmer}>{@render steam(step===10 && p>.85?104:157,step===10 && p>.85?102:91,p)}</g>{/if}
{/if}
