<svelte:options namespace="svg" />
<script lang="ts">
  import BalloonWhisk from './BalloonWhisk.svelte';
  import CrushPepper from './SichuanEggplantPepper.svelte';
  import { bowl, spoon, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { cupPour, stream } from './OssobucoFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { dipBit, flour, flecks, pepperBits, pieces, salt, saltDish, strip, tray, vegetables } from './SaltPepperSquidFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const grains=sites(15), powder=['#f8f3e3','#eaddbd'];
  const dipY=129;
  const bedX=(i:number)=>(i%3-1)*49+(i<3?-5:5);
  const bedY=(i:number)=>i<3?-7:5;
</script>

{#snippet measure(t:number,x:number,y:number,kind:'sugar'|'fish'|'pepper'|'salt',targetY:number)}
  {@const tilt=ease(t,.06,.30)-ease(t,.72,.90)}
  {@const empty=ease(t,.29,.68)}
  {@const leave=ease(t,.77,1)}
  {#if t>0 && t<1}
    <g transform="translate({x+29*leave} {y-24*leave}) rotate({-46*tilt}) scale(.79)" opacity={ease(t,0,.07)-leave}>
      {@render spoon()}
      {#if empty<1}<g transform="translate(-1 -2) scale({1-empty})">
        <ellipse rx="12" ry={kind==='fish'?4.2:5.7} fill={kind==='fish'?'#98623d':kind==='pepper'?'#81614a':'#fff4d9'} stroke="none"/>
        {#if kind==='pepper'}{#each grains as s (s.i)}<g transform="translate({10*s.x} {4*s.y}) scale(.68)">{@render pepperBits(s.i)}</g>{/each}{/if}
      </g>{/if}
    </g>
    {#if kind==='fish'}{@render stream(x-7,y+6,x-11,targetY,'#b17f53',3,ease(t,.28,.37)-ease(t,.58,.67))}
    {:else}
      {#each grains as g (g.i)}
        {@const f=part(t,.24+.018*g.i,.47+.019*g.i)}
        {#if f>0 && f<1}<g transform="translate({x-6+mix(4,17,f)*g.x} {mix(y+2,targetY+g.y*5,f*f)}) scale(.86)">
          {#if kind==='pepper'}{@render pepperBits(g.i)}{:else}{@render salt(g.i)}{/if}
        </g>{/if}
      {/each}
    {/if}
  {/if}
{/snippet}
{#snippet sauce()}
  {@const setAside=ease(p,.87,.985)}
  {@const vinegar=part(p,.015,.25)}
  {@const fish1=part(p,.40,.50)}
  {@const fish2=part(p,.50,.60)}
  {@const sugar=part(p,.25,.40)}
  {@const turn=part(p,.61,.858)}
  {@const swirl=turn*3*Math.PI}
  {@const volume=ease(vinegar,.24,.8)}
  {@const amber=.5*(ease(fish1,.3,.68)+ease(fish2,.3,.68))}
  <g transform="translate({160+80*setAside} {dipY-46*setAside}) scale({1.10-.40*setAside})">
    {@render bowl()}
    {#if volume>0}<ellipse rx={62*Math.sqrt(volume)} ry={13.5*Math.sqrt(volume)} fill={'rgb('+mix(232,215,amber)+' '+mix(214,182,amber)+' '+mix(165,124,amber)+')'} stroke="#b59b6d" stroke-width="1"/>{/if}
    {#each vegetables as s (s.i)}
      {@const a=Math.atan2(s.y,s.x)+swirl}
      {@const rad=Math.hypot(s.x,s.y)}
      {@const x=mix(-34+(s.i%3)*34+12*s.x,57*rad*Math.cos(a),ease(turn,0,.57))}
      {@const y=mix(7*s.y,10*rad*Math.sin(a),ease(turn,0,.57))}
      <g transform="translate({x} {y}) rotate({s.angle+swirl*13}) scale(.80)">{@render dipBit(s.i)}</g>
    {/each}
    {#each grains as s (s.i)}
      {@const settled=ease(sugar,.47+.019*s.i,.50+.019*s.i)}
      {@const dissolved=ease(turn,.1+s.i*.018,.58+s.i*.018)}
      {#if settled>0 && dissolved<1}<g opacity={settled*(1-dissolved)} transform="translate({-21+10*s.x+22*Math.sin(swirl)*dissolved} {1+4*s.y}) scale({.78-.38*dissolved})">{@render salt(s.i)}</g>{/if}
    {/each}
    {#if turn>0 && turn<1}
      {@const grip=ease(turn,0,.12)-ease(turn,.86,1)}
      <g opacity={grip} transform="translate({37*Math.sin(swirl)} {7*Math.cos(swirl)-21*(1-grip)}) rotate({-13+16*Math.sin(swirl)}) scale(.91)">{@render spoon()}</g>
    {/if}
  </g>
  {#if vinegar<1}<g opacity={1-ease(vinegar,.84,1)}>{@render cupPour(vinegar,135,63,149,dipY,'#ded4a9',.85,.78)}</g>{/if}
  {@render measure(sugar,143,69,'sugar',dipY)}{@render measure(fish1,184,72,'fish',dipY)}{@render measure(fish2,184,72,'fish',dipY)}
{/snippet}
{#snippet flourPour(t:number,right:boolean)}
  {@const side=right?1:-1}
  {@const tilt=ease(t,.05,.27)-ease(t,.72,.88)}
  {@const gone=ease(t,.81,1)}
  {@const x=160+side*(42+48*gone)}
  {@const y=69-33*gone}
  {@const remain=1-ease(t,.23,.70)}
  {#if gone<1}<g transform="translate({x} {y}) rotate({-side*47*tilt}) scale(.58 .61) translate({side*65} 0)" opacity={1-gone}>
    {@render bowl()}
    {#if remain>0}<g transform="translate({-side*28*(1-remain)} 0) scale({Math.sqrt(remain)})"><path d="M-61 1Q-57 -7 -41 -8Q-21 -23 -3 -20Q10 -23 23 -15Q42 -16 49 -6Q62 -4 62 1Q56 11 15 13Q-47 15 -61 1Z" fill={powder[+right]} stroke="#cabb9d" stroke-width="1.3"/></g>{/if}
  </g>{/if}
  {#each grains as s (s.i)}
    {@const f=part(t,.22+.019*s.i,.43+.019*s.i)}
    {#if f>0 && f<1}<ellipse cx={mix(x,160+side*25,f)+s.x*mix(3,14,f)} cy={mix(y+1,125+4*s.y,f*f)} rx={2.2+(s.i%3)*.65} ry="1.5" fill={powder[+right]} stroke="#cbbd9e" stroke-width=".45"/>{/if}
  {/each}
{/snippet}
{#snippet dryMix()}
  {@const corn=part(p,.01,.238)}
  {@const wheat=part(p,.238,.465)}
  {@const pepper=part(p,.465,.585)}
  {@const salt1=part(p,.585,.67)}
  {@const salt2=part(p,.67,.755)}
  {@const whisk=part(p,.755,.98)}
  {@const blend=ease(whisk,.04,.89)}
  <g transform="translate(153 130) scale(1.36 1.00)">{@render bowl()}
    {#each [corn,wheat] as t,j (j)}
      {@const q=ease(t,.42,.71)}
      {#if q>0 && blend<1}<g transform="translate({(j?22:-22)*(1-blend)} 0) scale({(.62+.38*blend)*Math.sqrt(q)} {(.95+.05*blend)*Math.sqrt(q)})" opacity={1-blend}>
        {@render flour(0)}{#if j===0}<ellipse rx="56" ry="10" fill="#fffcf0" opacity=".8" stroke="none"/>{/if}
      </g>{/if}
    {/each}
    {#if blend>0}<g opacity={blend}>{@render flour(1)}</g>{/if}
    {#if blend<1}
      {#each flecks as s (s.i)}
        {@const arrival=ease(pepper,.44+.29*s.i/35,.51+.29*s.i/35)}
        {#if arrival>0}<g transform="translate({-10+15*s.x+blend*s.x*29} {-1+5*s.y}) rotate({s.angle}) scale(.73)" opacity={arrival*(1-blend)}>{@render pepperBits(s.i)}</g>{/if}
      {/each}
      {#each grains as s (s.i)}
        {@const amount=(ease(salt1,.47,.77)+ease(salt2,.47,.77))*.5}
        {#if amount>0}<g transform="translate({18+10*s.x+blend*s.x*18} {5*s.y-1}) scale(.8)" opacity={amount*(1-blend)}>{@render salt(s.i)}</g>{/if}
      {/each}
    {/if}
  </g>
  {@render flourPour(corn,false)}{@render flourPour(wheat,true)}
  {@render measure(pepper,145,72,'pepper',127)}{@render measure(salt1,183,69,'salt',128)}{@render measure(salt2,183,69,'salt',128)}
  {#if whisk>0 && whisk<1}
    {@const contact=ease(whisk,0,.12)-ease(whisk,.87,1)}
    {@const wave=Math.sin(whisk*4*Math.PI)}
    <g opacity={contact} transform="translate({152+49*wave} {126+7*Math.cos(whisk*4*Math.PI)-24*(1-contact)}) rotate({16-16*wave}) scale(.89)"><BalloonWhisk/></g>
  {/if}
{/snippet}
{#snippet lining()}
  {@const first=ease(p,.04,.41)}
  {@const second=ease(p,.41,.76)}
  {@const nearby=ease(p,.73,.975)}
  <g transform="translate(141 134) scale(.91 .90)">{@render tray(first,p>.36?second:-1)}</g>
  <g transform="translate({mix(334,273,nearby)} {mix(78,82,nearby)})">{@render saltDish()}</g>
{/snippet}
{#snippet coating()}
  {@const tip=ease(p,.035,.16)-ease(p,.39,.49)}
  {@const exit=ease(p,.38,.52)}
  {@const toss=2*part(p,.49,.95)}
  {@const wave=Math.sin(2*Math.PI*toss)}
  {@const arch=Math.sin(Math.PI*(toss%1))**2}
  {@const bx=153+9*wave}
  {@const by=130-7*arch}
  <g transform="translate({bx} {by}) rotate({7*wave}) scale(1.36 1)">{@render bowl()}{@render flour()}</g>
  {#if exit<1}<g transform="translate({119-67*exit} {73-48*exit}) rotate({32*tip}) scale(.75 .83) translate(-75 0)" opacity={1-exit}>{@render plate()}</g>{/if}
  {#each pieces as i (i)}
    {@const start=.11+.031*i}
    {@const fall=ease(p,start,start+.18)}
    {@const rad=32*tip*Math.PI/180}
    {@const u=.75*(-74+(i%3-1)*41)*(1-ease(p,start-.06,start))}
    {@const v=.83*((i<3?-1:1)*7)*(1-ease(p,start-.06,start))}
    {@const t=2*part(toss,i*.023,2)}
    {@const flight=Math.sin(Math.PI*(t%1))**2}
    {@const turn=180*t}
    {@const roll=i%2?1:-1}
    {@const angle=7*wave*Math.PI/180}
    {@const dx=mix(bedX(i),-bedX(i),ease(t,0,1)-ease(t,1,2))}
    {@const dy=bedY(i)}
    {@const x=mix(119+u*Math.cos(rad)-v*Math.sin(rad),bx+dx*Math.cos(angle)-dy*Math.sin(angle),fall)}
    {@const y=mix(73+u*Math.sin(rad)+v*Math.cos(rad),by+dx*Math.sin(angle)+dy*Math.cos(angle)-35*flight,fall*fall)}
    {@const cover=.18*ease(fall,.91,1)+.46*ease(t,.25,.94)+.36*ease(t,1.20,1.88)}
    <g transform="translate({x} {y}) rotate({(i%3-1)*4+32*tip*(1-fall)+roll*20*flight+7*wave}) scale(.78 {(.71-.32*Math.sin(turn*Math.PI/180)**2)})">{@render strip(i,cover)}</g>
  {/each}
{/snippet}

{#if step===3}{@render sauce()}
{:else if step===5}<g class="two-peppers"><CrushPepper progress={p}/></g>
{:else if step===6}{@render dryMix()}
{:else if step===7}{@render lining()}
{:else if step===10}{@render coating()}{/if}

<style>
  /* The first two grinding stations are black pepper; the last two are red Sichuan husks. */
  .two-peppers :global(g[transform^='translate(-'][transform*='rotate(']:has(> path[fill='#a3513f'], > path[fill='#bd6a4d'], > g[transform='scale(1.48 1.15)'])) { filter: grayscale(.94) brightness(.52); }
</style>
