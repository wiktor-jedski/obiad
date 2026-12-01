<svelte:options namespace="svg" />

<script lang="ts">
  import { bowl, ease, mix, part, spoon } from './ZucchiniKitchen.svelte';
  import { sites } from './MejadraKitchen.svelte';
  import { basket } from './TarbesSaladFood.svelte';
  import { ribbon } from './FalafelPitaFood.svelte';
  import { radishSlice, cucumberSlice } from './BulgarianGreenSaladPrep.svelte';
  import { ring } from './PotatoSaladFood.svelte';
  import { measuringCup } from './CarbonaraFood.svelte';
  import { shaker, tongs } from './KatsuCoating.svelte';
  import { eggRound } from './LiegeoiseSaladFood.svelte';
  import { olive } from './AjiFood.svelte';
  import { sprig } from './ChickenCouscousFood.svelte';
  import { plate } from './PierogiFood.svelte';

  let { step, progress: p }: { step: number; progress: number } = $props();
  const counts = [41,12,13,22];
  const feeders = [47,123,198,274];
  const pieces = counts.flatMap((count,k)=>sites(count).map(s=>{
    const a=1.44*k;
    const u=s.x*Math.cos(a)-s.y*Math.sin(a), v=s.x*Math.sin(a)+s.y*Math.cos(a);
    // The ribbons cover the bowl; the other ingredients land in loose neighboring patches.
    const x=k===0?u:.72*u+[-.01,-.23,.25,.02][k];
    const y=k===0?v:.74*v+[0,-.10,.06,.12][k];
    return {k, j:s.i, key:`${k}-${s.i}`, sx:s.x, sy:s.y, x, y, a:s.angle+12*Math.sin(s.i), xf:-.94*u, yf:-.87*v};
  }));
  type Piece = typeof pieces[number];
  const garnish = [
    {k:0,n:1,x:-.64,y:-.04}, {k:0,n:2,x:.32,y:-.26}, {k:0,n:3,x:.59,y:.23},
    {k:1,n:0,x:-.34,y:.36}, {k:1,n:1,x:.47,y:-.04}, {k:1,n:2,x:-.18,y:-.53},
    {k:2,n:0,x:-.49,y:-.27}, {k:2,n:1,x:.11,y:.38}
  ];
  const salted = pieces.filter(s=>s.k!==0 && s.j%2===0).sort((a,b)=>a.x-b.x);
  const opening = $derived(step===9?ease(p,.39,.56):0);
  const present = $derived(step===9?ease(p,.84,.99):0);
  const bx = $derived(160-86*opening-189*present);
  const by = $derived(130-4*opening);
  const bs = $derived(1-.35*opening);
  const px = $derived(413-193*opening-60*present);
  const py = $derived(146-13*present);
  const ps = $derived(1+.39*present);
  const service = $derived(step===9?part(p,.54,.84):0);
  const carry = $derived(ease(service,.24,.71));
  const grip = $derived(ease(service,.12,.27)-ease(service,.66,.85));
  const folding = $derived(step===8?2*part(p,.045,.95):step>8?2:0);

  const groupT = (k:number) => step===5?part(p,.02+.23*k,.265+.23*k):1;
  const feedX = (k:number,t:number) => feeders[k]+(160-feeders[k])*.45*ease(t,0,.24);
  const feedY = (t:number) => 51-57*ease(t,.8,1);
  const feedTilt = (k:number,t:number) => (k<2?1:-1)*.68*(ease(t,.07,.29)-ease(t,.76,.96));
  const mound = (x:number,y:number) => -7+16*y-10*(1-x*x-y*y);
  const serving = (x:number,y:number) => ((x-.38)/.69)**2+((y-.06)/.88)**2<1;

  function place(x:number,y:number,xf:number,yf:number, plated:boolean, top=0){
    const a=plated?carry:0, closed=plated?grip:0;
    const destX=px+(xf-.38)*77*ps, destY=py+((yf-.06)*14-6-top)*ps;
    const jawX=mix(bx+31*bs,px,a), jawY=mix(by-9*bs,py-4,a);
    return {
      x:mix(mix(bx+x*bs,destX,a),jawX+(xf-.38)*24,closed),
      y:mix(mix(by+y*bs,destY,a),jawY+(yf-.06)*7-top,closed)-45*Math.sin(Math.PI*a),
      size:mix(bs,.98*ps,a)
    };
  }
  function pose(s:Piece){
    const side=Number(s.x>=0);
    const f=part(folding-side), turn=ease(f,.23,.74);
    const grip=ease(f,.12,.30)-ease(f,.67,.85);
    const x=mix(s.x,s.xf,turn), y=mix(s.y,s.yf,turn);
    const jaw=(side?1:-1)*mix(.49,-.40,turn);
    const u=mix(x,jaw+(s.x-(side?.49:-.49))*.5,grip);
    const v=mix(y,y*.51,grip);
    const pos=place(u*84,mound(u,v)-29*Math.sin(Math.PI*turn),s.xf,s.yf,serving(s.xf,s.yf));
    const t=groupT(s.k), a=feedTilt(s.k,t), sideLip=s.k<2?1:-1;
    const at=.25+.31*s.j/(counts[s.k]-1), slide=ease(t,at-.14,at), fall=part(t,at,at+.24);
    const xx=mix(s.sx*21,sideLip*27,slide), yy=mix(-3+s.sy*5,0,slide);
    const fromX=feedX(s.k,t)+xx*Math.cos(a)-yy*Math.sin(a), fromY=feedY(t)+xx*Math.sin(a)+yy*Math.cos(a);
    return {x:mix(fromX,pos.x,fall), y:mix(fromY,pos.y,fall*fall), size:mix(.51,pos.size,fall), a:s.a*(s.k===0?.97:.48)+(side?21:-21)*turn+22*Math.sin(Math.PI*turn)};
  }
  const spoonStart = (n:number) => .215*n;
  const ciderT = (n:number) => step===6?part(p,spoonStart(n),spoonStart(n)+.215):Number(step>6);
  const oilT = $derived(step===6?part(p,.43,.982):Number(step>6));
  const coating = (s:Piece,oil:boolean) => {
    if(step<6)return 0;
    const where=(84*s.x+71)/144;
    const n=where<.5?0:1;
    const travel=oil?ease(oilT,.29,.80):ease(ciderT(n),.35,.76);
    const hit=oil?where:(2*where-n);
    const wetted=part(travel,Math.max(0,hit-.045),Math.min(1,Math.max(.09,hit+.055)));
    const streak=oil?.40+.58*Math.cos(s.y*3.1-s.x*2.8)**2:.45+.5*Math.sin(2*s.y+.8*s.x)**2;
    return mix(wetted*streak,oil?.94:.65,ease(folding-Number(s.x>=0),.28,.88));
  };
  const saltT = $derived(step===7?part(p,.025,.965):Number(step>7));
  const shakeX = (t:number) => 94+132*ease(t,.12,.76);
  const garnT = $derived(step===9?part(p,.015,.405):0);
  const dishA = $derived(.54*(ease(garnT,.04,.22)-ease(garnT,.78,.96)));
  const dishX = $derived(111+33*ease(garnT,0,.24)+58*ease(garnT,.83,1));
  const dishY = $derived(61-45*ease(garnT,.81,1));
</script>

{#snippet vegetable(s:Piece)}
  {#if s.k===0}<g transform="scale(1.02 .87)">{@render ribbon(s.j)}</g>
  {:else if s.k===1}<g transform="scale(.82 .58)">{@render radishSlice()}</g>
  {:else if s.k===2}<g transform="scale(.90 .59)">{@render cucumberSlice()}</g>
  {:else}<g transform="scale(1.02 .91)">{@render ring(s.j%5===0?0:1+s.j%2)}</g>{/if}
  {#if step>=6}
    {@const amber = coating(s,false)}
    {@const oil = coating(s,true)}
    <g fill="none" stroke-linecap="round">
      <path d={s.k===3?'M-3 -1 l1 -.6':s.k===0?'M-9 4 q3 -.6 5 -4':'M-6 2 q3 -1.6 7 -1.2'} stroke="#b48342" stroke-width={s.k===3?1.15:1.75} opacity={amber*.78} />
      <path d={s.k===3?'M.5 -1.6 l1 .3':s.k===0?'M2 -1 q3 2 7 -4':'M-7 -2 q3 -3.2 7 -2.6'} stroke="#f8e394" stroke-width={s.k===3?1.2:2.1} opacity={oil} />
    </g>
  {/if}
{/snippet}

{#snippet dressing()}
  {#each [0,1] as n (n)}
    {@const t = ciderT(n)}
    {@const sweep = ease(t,.28,.69)}
    {@const x = 89+(n+sweep)*72}
    {@const y = 75+3*Math.sin(sweep*2*Math.PI)}
    {@const tip = ease(t,.07,.28)-ease(t,.74,.91)}
    {@const empty = ease(t,.26,.7)}
    {@const head = part(t,.24,.34)}
    {@const tail = part(t,.70,.80)}
    {#if p>=spoonStart(n) && t<1}
      <g transform="translate({x} {y-10*ease(t,.82,1)}) rotate({-46*tip}) scale(.77) translate(12 -3)" opacity={1-ease(t,.83,1)}>
        {@render spoon()}
        <ellipse cy="-1.6" transform="rotate(-20)" rx={11.8*(1-empty)} ry={4.6*(1-empty)} fill="#ba793e" stroke="#90613c" stroke-width=".9" />
      </g>
      {#if head>tail}<path d="M{x} {y} Q{x-3} 87 {x-1} {115+3*Math.cos(sweep*2*Math.PI)}" fill="none" stroke="#c58c50" stroke-width="2.75" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />{/if}
    {/if}
  {/each}
  {#if oilT>0 && oilT<1}
    {@const sweep = ease(oilT,.26,.76)}
    {@const x = 89+144*sweep}
    {@const y = 58+5*Math.sin(sweep*2*Math.PI)}
    {@const tip = ease(oilT,.05,.22)-ease(oilT,.81,.94)}
    {@const head = part(oilT,.22,.31)}
    {@const tail = part(oilT,.77,.86)}
    {@const empty = ease(oilT,.24,.77)}
    <g transform="translate({x} {y-15*ease(oilT,.87,1)}) rotate({-84*tip}) scale(.79) translate(27 25)" opacity={ease(oilT,0,.07)-ease(oilT,.89,1)}>
      {@render measuringCup(0)}
      {#if empty<1}
        <!-- One eighth cup pools against the lowered spout before the stream starts. -->
        <g transform="translate(-27 -25) scale({1-empty}) translate(27 25)">
          <path d="M{mix(-16,-27,tip)} {mix(15,-25,tip)} L{mix(16,-17,tip)} {mix(15,-22,tip)} L{mix(15,-17,tip)} {mix(20,6,tip)} L{mix(-15,-19,tip)} {mix(20,0,tip)} L{mix(-16,-20,tip)} {mix(18,-17,tip)}Z" fill="#d9b746" stroke="none" />
        </g>
      {/if}
    </g>
    {#if head>tail}<path d="M{x} {y} Q{x-2} 88 {x-1} {115+3*Math.sin(sweep*3*Math.PI)}" fill="none" stroke="#e3bd4d" stroke-width="3.3" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail} />{/if}
  {/if}
{/snippet}

{#snippet season()}
  {#if step===7 && saltT<1}<g transform="translate(0 {-28*(1-ease(saltT,0,.13))+(-28)*ease(saltT,.82,1)})" opacity={1-ease(saltT,.83,1)}>{@render shaker(shakeX(saltT),false,saltT)}</g>{/if}
  {#each salted as s,i (s.key)}
    {@const at=.13+.58*i/(salted.length-1)}
    {@const fall=part(saltT,at,at+.16)}
    {#if fall>0}
      {@const pos=pose(s)}
      <path transform="translate({mix(shakeX(at)+5*Math.sin(at*7*Math.PI),pos.x+2.4*pos.size,fall)} {mix(64+3*Math.sin(at*9*Math.PI),pos.y-2.7*pos.size,fall*fall)}) rotate({s.a}) scale({pos.size})" d="M-1.3 -.5 L-.1 -1.5 1.5 -.2 .8 1.2 -.8 1Z" fill="#fff9e4" stroke="#ada780" stroke-width=".55" opacity={1-.83*ease(folding,0,1.9)} />
    {/if}
  {/each}
{/snippet}

{#snippet fold()}
  {@const batch=Math.min(1,Math.floor(folding))}
  {@const f=folding-batch}
  {@const turn=ease(f,.23,.74)}
  {@const side=batch?1:-1}
  {@const reach=ease(f,.01,.16)-ease(f,.82,.99)}
  {@const jaw = side*mix(.49,-.40,turn)+(batch?0:.09*ease(f,.83,1))}
  {#if folding<1.99}
    <g transform="translate({bx+84*jaw} {by-15-29*Math.sin(Math.PI*turn)-42*(1-reach)}) scale(.9)" opacity={1-ease(folding,1.82,1.99)}>
      {@render tongs(1-ease(f,.11,.26)+ease(f,.67,.83))}
    </g>
  {/if}
{/snippet}

{#snippet garnishes()}
  {#if garnT<1}<g transform="translate({dishX} {dishY}) rotate({dishA*180/Math.PI}) scale(.64 .6)" opacity={1-ease(garnT,.86,1)}>{@render plate()}</g>{/if}
  {#each garnish as g,i (g)}
    {@const at=.19+.37*i/(garnish.length-1)}
    {@const slide=ease(garnT,at-.115,at)}
    {@const fall=part(garnT,at,at+.235)}
    {@const sx=mix(-29+9*(i%4)+13*Math.floor(i/4),36,slide)}
    {@const sy=mix(-3+(i%3)*1.8,0,slide)}
    {@const pos=place(84*g.x,mound(g.x,g.y)-4,g.x,g.y,serving(g.x,g.y),4)}
    <g transform="translate({mix(dishX+sx*Math.cos(dishA)-sy*Math.sin(dishA),pos.x,fall)} {mix(dishY+sx*Math.sin(dishA)+sy*Math.cos(dishA),pos.y,fall*fall)}) rotate({(i%3-1)*18+dishA*57*(1-fall)}) scale({mix(.54,pos.size,fall)})">
      {#if g.k===0}<g transform="scale(.90 .76)">{@render eggRound(g.n)}</g>
      {:else if g.k===1}<g transform="rotate(-20) scale(.8 .71)">{@render olive()}</g>
      {:else}<g transform="rotate({g.n?19:-13}) scale(.48 .39)">{@render sprig()}</g>{/if}
    </g>
  {/each}
{/snippet}

<g transform="translate({bx} {by}) scale({bs*1.52} {bs*1.07})">{@render bowl()}</g>
{#if opening>0}<g transform="translate({px} {py}) scale({ps*1.16} {ps*1.13})">{@render plate()}</g>{/if}
{#if step===5}
  {#each feeders as _,k (k)}
    {@const t=groupT(k)}
    {#if t<1}<g transform="translate({feedX(k,t)} {feedY(t)}) rotate({feedTilt(k,t)*180/Math.PI}) scale(.385 .41)" opacity={1-ease(t,.82,1)}>
      {#if k===0}{@render basket()}{:else}{@render bowl()}{/if}
    </g>{/if}
  {/each}
{/if}
{#if service>0 && service<1}
  {@const reach=ease(service,0,.15)-ease(service,.82,1)}
  <g transform="translate({mix(bx+31*bs,px,carry)} {mix(by-9*bs,py-4,carry)-45*Math.sin(Math.PI*carry)-36*(1-reach)}) rotate({-26*ease(service,.67,.84)}) scale(1.34)" opacity={reach}>{@render spoon()}</g>
{/if}
{#each pieces as s (s.key)}
  {@const pos=pose(s)}
  <g transform="translate({pos.x} {pos.y}) rotate({pos.a}) scale({pos.size})">{@render vegetable(s)}</g>
{/each}
{#if step===6}{@render dressing()}{/if}
{#if step>=7}{@render season()}{/if}
{#if step===8}{@render fold()}{/if}
{#if step===9}{@render garnishes()}{/if}
