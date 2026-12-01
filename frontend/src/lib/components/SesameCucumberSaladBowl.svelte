<svelte:options namespace="svg" />

<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { ease, mix, part } from './ZucchiniKitchen.svelte';

  type Site = ReturnType<typeof sites>[number];
  type Spice = 'chilli'|'basil'|'sesame';
  type Speck = {s:Site; i:number; dx:number; dy:number; a:number};
  const pieces = sites(44).sort((a,b)=>a.y-b.y);
  const salts = pieces.filter(s=>s.i%2===0).sort((a,b)=>a.x-b.x);
  const radians = Math.PI/180;

  // Carry each handful up and across the other cucumbers, then open the tongs.
  function pose(s:Site, folding:number) {
    const group = s.x<0 ? 0 : 1;
    const grasped = Math.abs(Math.abs(s.x)-.49)<.29 && Math.abs(s.y)<.64;
    const turn = grasped ? ease(folding,group+.20,group+.77) : 0;
    const arch = Math.sin(Math.PI*turn);
    const u = s.x*(1-2*turn);
    const v = s.y*(1-2*turn);
    return {x:161+80*u, y:129+12*v-14*(1-s.x*s.x-s.y*s.y)-arch*(32-11*Math.abs(s.y)),
      a:s.angle*.70+(group===0?1:-1)*turn*(30+s.i%4*11)};
  }
  function specks(n:number, stride:number, folded:boolean):Speck[] {
    return Array.from({length:n},(_,i)=>({s:pieces[i*stride%pieces.length], i,
      dx:(i*11%9-4)*.85, dy:(i*5%7-3)*.65-1.6, a:i*47%165-82}))
      .sort((a,b)=>pose(a.s,folded?2:0).x+a.dx-pose(b.s,folded?2:0).x-b.dx);
  }
  const flakes=specks(25,7,false);
  const herbs=specks(19,5,false);
  const seeds=specks(52,13,true);
  const seedLoads=[seeds.slice(0,26),seeds.slice(26)];
  function tray(t:number) {
    const tip=ease(t,.05,.22)-ease(t,.78,1), exit=ease(t,.79,1);
    return {x:126+13*tip-115*exit,y:64+6*tip-25*exit, angle:4+21*tip};
  }
  function seasoningTool(t:number, first:number, last:number, kind:Spice) {
    const enter=ease(t,.015,.15), exit=ease(t,.80,1);
    const sweep=ease(t,.17,.74), tip=enter-ease(t,.78,.94);
    return {x:mix(first,last,sweep)+(kind==='basil'?-1:1)*(14*(1-enter)+35*exit),
      y:(kind==='basil'?68:83)-13*(1-enter)-28*exit+3*Math.sin(sweep*2*Math.PI),
      a:kind==='basil'?27*tip:-37*tip, z:kind==='basil'?.44:.89};
  }
</script>

<script lang="ts">
  import { board, bowl, spoon } from './ZucchiniKitchen.svelte';
  import { shaker, tongs } from './KatsuCoating.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { oilBottle } from './ChickenCouscousTools.svelte';
  import { vinegarFlask } from './SweetAndSourChickenFood.svelte';
  import { bite, chilli, basilRibbon, sesame } from './SesameCucumberSaladFood.svelte';

  let {step, progress:p}: {step:number; progress:number} = $props();
  const transfer=$derived(step===5?part(p,0,.54):1);
  const salt=$derived(step===5?part(p,.53,.98):1);
  const fold=$derived(step===8?2:step===7?2*part(p,.64,.98):0);
  const plank=$derived(tray(transfer));
  const saltX=(v:number)=>91+140*ease(v,.16,.76);
  function coating(s:Site) {
    if(step===5)return 0;
    if(step===8)return 1;
    const pulse=s.x<0?0:1;
    return .44*ease(p,.04+pulse*.092+Math.abs(s.y)*.012,.115+pulse*.092)+
      .30*ease(p,.225+pulse*.092+Math.abs(s.y)*.012,.295+pulse*.092)+.26*ease(fold,0,1.8);
  }
</script>

{#snippet salad()}
  <g transform="translate(161 133) scale(1.38 .99)">{@render bowl()}</g>
  {#if transfer<1}
    <g transform="translate({plank.x} {plank.y}) rotate({plank.angle}) scale(.44 .50) translate(-282 -150)" opacity={1-ease(transfer,.80,1)}>{@render board()}</g>
  {/if}
  {#each pieces as s (s.i)}
    {@const at=.21+.38*(1-s.x)/2+.14*(s.y+1)/2}
    {@const slide=ease(transfer,at-.18,at)}
    {@const drop=part(transfer,at,at+.18)}
    {@const u=.44*(-122+92*s.x)*(1-slide)}
    {@const v=.50*(-25+28*s.y)*(1-slide)}
    {@const rad=plank.angle*radians}
    {@const lip=drop>0?tray(at):plank}
    {@const pos=pose(s,fold)}
    {@const sx=lip.x+u*Math.cos(rad)-v*Math.sin(rad)}
    {@const sy=lip.y+u*Math.sin(rad)+v*Math.cos(rad)}
    <g transform="translate({mix(sx,pos.x,drop)} {mix(sy,pos.y,drop*drop)}) rotate({mix(plank.angle+s.angle*.36,pos.a,drop)}) scale({mix(.62,.95+.11*(s.i%3),drop)})">
      {@render bite(s.i,coating(s))}
    </g>
  {/each}
{/snippet}

{#snippet salting()}
  {#if step===5 && p>=.53 && salt<1}<g opacity={ease(salt,0,.12)-ease(salt,.82,1)}>{@render shaker(saltX(salt),false,salt)}</g>{/if}
  {#each salts as s,i (s.i)}
    {@const at=.18+.53*i/(salts.length-1)}
    {@const drop=part(salt,at,at+.16)}
    {@const pos=pose(s,fold)}
    {#if drop>0}
      <g transform="translate({mix(saltX(at)+5*Math.sin(at*7*Math.PI),pos.x-1.4,drop)} {mix(64+3*Math.sin(at*9*Math.PI),pos.y-2.7,drop*drop)}) rotate({s.angle})" opacity={step===5?1:1-.83*coating(s)}>
        <path d="M-1.8 -.25 l1.2 -1.35 1.65 .55 .55 1.6 -1.65 .65Z" fill="#fffdf1" stroke="#aaa68b" stroke-width=".58"/>
        <path d="M2.4 .3 l1 -1 .85 .9 -.9 .8Z" fill="#fffdf1" stroke="none"/>
      </g>
    {/if}
  {/each}
{/snippet}

{#snippet measures()}
  {#if p<.183}
    <g opacity={1-ease(p,.16,.183)}>
      <g transform="translate(48 62) rotate(84) scale(.82) translate(-167 -62)">{@render oilBottle(0)}</g>
      <ellipse cx="48" cy="90" rx="9" ry="6" fill="#f2e1b4" stroke="#b69b6b" stroke-width=".9"/>
      {#each [-4,0,4] as dx,i (dx)}<g transform="translate({48+dx} {90+i%2}) rotate({-46+i*31}) scale(.88)">{@render sesame(i)}</g>{/each}
    </g>
  {:else if p<.378}
    <g transform="translate(48 84) scale(.85)" opacity={ease(p,.183,.20)-ease(p,.35,.378)}>{@render vinegarFlask()}</g>
  {/if}
  {#each [0,1,2,3] as j (j)}
    {@const start=j*.092}
    {@const t=part(p,start,start+.092)}
    {#if p>=start && t<1}
      {@const vinegar=j>=2}
      {@const color=vinegar?'#dfd9a9':'#bb7835'}
      {@const x=138+47*(j%2)}
      {@const y=117+(j%2?4:0)}
      {@const approach=ease(t,.02,.25)}
      {@const exit=ease(t,.77,1)}
      {@const tip=ease(t,.18,.38)-ease(t,.74,.92)}
      {@const level=1-ease(t,.34,.69)}
      {@const pourY=vinegar?96:79}
      {@const top=pourY-7*(1-approach)-19*exit}
      {@const head=part(t,.32,.44)}
      {@const tail=part(t,.68,.78)}
      {#if head>tail}<path d="M{x} {mix(pourY,y,tail)} L{x} {mix(pourY,y,head)}" stroke={color} fill="none" stroke-width={vinegar?3.7:3} />{/if}
      <g transform="translate({x-24*(1-approach)+33*exit} {top}) rotate({-44*tip}) scale({vinegar?1.06:.80}) translate(12 -3)" opacity={1-exit}>
        {@render spoon()}
        {#if level>0}<ellipse cx={-3*(1-level)} cy="-1.2" rx={11.5*Math.sqrt(level)} ry={4.5*Math.sqrt(level)} transform="rotate(-20)" fill={color} stroke={vinegar?'#afa878':'#a66b2b'} stroke-width=".65"/>{/if}
      </g>
    {/if}
  {/each}
{/snippet}

<!-- The same specks ride the spoon/saucer, slide to its lowered edge and land
     on particular cucumber pieces. Those pieces carry them through the toss. -->
{#snippet sprinkle(raw:number, load:Speck[], kind:Spice)}
  {#if raw>=0}
    {@const t=Math.min(1,raw)}
    {@const final=kind==='sesame'?2:0}
    {@const first=pose(load[0].s,final).x}
    {@const last=pose(load[load.length-1].s,final).x}
    {@const tool=seasoningTool(t,first,last,kind)}
    {#if t<1}
      <g transform="translate({tool.x} {tool.y}) rotate({tool.a}) scale({tool.z})" opacity={1-ease(t,.80,1)}>
        {#if kind==='basil'}<g transform="translate(-77 0)">{@render plate()}</g>
        {:else}<g transform="translate(12 -3)">{@render spoon()}</g>{/if}
      </g>
    {/if}
    {#each load as b,j (b.i)}
      {@const at=.19+.49*j/(load.length-1)}
      {@const fall=part(t,at,at+.17)}
      {@const slide=ease(t,at-.11,at)}
      {@const from=fall>0?seasoningTool(at,first,last,kind):tool}
      {@const rr=from.a*radians}
      {@const localX=kind==='basil'?(-79+(b.i*17%91)-45):(12+(b.i*7%18)-8.5)}
      {@const localY=kind==='basil'?(b.i*7%17)-8:(-4+(b.i*3%7)-3)}
      {@const u=localX*from.z*(1-slide)}
      {@const v=localY*from.z*(1-slide)}
      {@const pos=pose(b.s,fold)}
      <g transform="translate({mix(from.x+u*Math.cos(rr)-v*Math.sin(rr),pos.x+b.dx,fall)} {mix(from.y+u*Math.sin(rr)+v*Math.cos(rr),pos.y+b.dy,fall*fall)}) rotate({b.a+46*fall+pos.a-b.s.angle*.70}) scale({mix(kind==='basil'?.81:.70,1,fall)})">
        {#if kind==='basil'}{@render basilRibbon(b.i)}{:else if kind==='chilli'}{@render chilli(b.i)}{:else}{@render sesame(b.i)}{/if}
      </g>
    {/each}
  {/if}
{/snippet}

{#snippet toss()}
  {#if fold>0 && fold<2}
    {@const j=fold<1?0:1}
    {@const f=fold-j}
    {@const turn=ease(f,.20,.77)}
    {@const reach=ease(f,.01,.16)-ease(f,.81,.98)}
    {@const side=j===0?-1:1}
    <g transform="translate({161+side*39*(1-2*turn)} {119-32*Math.sin(Math.PI*turn)-30*(1-reach)}) rotate({-12+22*turn}) scale(.94)" opacity={reach}>
      {@render tongs(1-ease(f,.12,.25)+ease(f,.70,.81))}
    </g>
  {/if}
{/snippet}

{@render salad()}
{@render salting()}
{#if step>=7}
  {#if step===7}{@render measures()}{/if}
  {@render sprinkle(step===8?1:(p-.369)/.145,flakes,'chilli')}
  {@render sprinkle(step===8?1:(p-.510)/.144,herbs,'basil')}
  {#if step===7}{@render toss()}{/if}
{/if}
{#if step===8}
  {#each seedLoads as load,i (load)}{@render sprinkle((p-i*.48)/.48,load,'sesame')}{/each}
{/if}
