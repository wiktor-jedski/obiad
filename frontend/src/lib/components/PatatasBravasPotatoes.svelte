<svelte:options namespace="svg" />
<script lang="ts">
  import KitchenOven from './KitchenOven.svelte';
  import { roastingPan } from './BakedChickenDrumsticksWithPotatoesFood.svelte';
  import { potatoCube } from './PaprikaCreamPorkStewFood.svelte';
  import { plate } from './BreadOmeletteFood.svelte';
  import { bowl, spoon, mix, ease, part } from './ZucchiniKitchen.svelte';
  import { oilBottle, steam } from './ChickenCouscousTools.svelte';
  import { shaker } from './KatsuCoating.svelte';
  import { chopped } from './ChickenCouscousFood.svelte';
  import { sites } from './MejadraKitchen.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const dishes=[82,238];
  const cubes=Array.from({length:18},(_,i)=>{
    const col=i%6, row=Math.floor(i/6), dish=Number(col>=3);
    return {i,row,col,dish,a:((i*71)%31)-15,x:77+32*col+Math.sin(i*1.7)*3,y:92+21*row+Math.cos(i*2.7)*2,
      px:dishes[dish]+((col%3)-1)*22+Math.sin(row*7+col)*4,py:124+row*11+Math.cos(i)*2};
  });
  const saltSites=sites(13), parsley=sites(22), pulp=sites(18);
  const red='#ae432c';
  const toss=$derived(step===10?part(p,.50,.96):1);
  const wave=$derived(Math.sin(toss*4*Math.PI)*Math.sin(toss*Math.PI));
  const serving=$derived(step===14?ease(p,.80,.99):0);
  function pose(x:number,y:number,cx:number,cy:number,size:number,angle:number){
    const a=angle*Math.PI/180,dx=(x-160)*size,dy=(y-117)*size;
    return [cx+dx*Math.cos(a)-dy*Math.sin(a),cy+dx*Math.sin(a)+dy*Math.cos(a)];
  }
</script>

{#snippet cube(i:number,oil:number,roast:number)}
  {@render potatoCube()}
  {#if roast>0}
    <g opacity={roast} stroke-linejoin="round" stroke-width="1.25">
      <path d="M-12 -6 L0 -10 L12 -5 L11 7 L0 12 L-12 7Z" fill={i%3?'#dca044':'#ce9039'} stroke="#a36531"/>
      <path d="M-12 -6 L0 -10 L12 -5 L0 1Z" fill={i%4?'#efbd61':'#e9ae4a'} stroke="#b07936"/>
      <path d="M0 1 12 -5 11 7 0 12Z" fill="#b97831" stroke="#9b612e"/>
      <path d={i%2?'M-11 0 l3 2 3 .3 2 3 -3 1 -4 -2Z M6 4 l3 -2 -.4 3 -3 2Z':'M-11 2 q3 3 6 2 l3 2 -1 2 -5 -1 -3 -2Z M4 5 l5 -2 -1 3 -3 1Z'} fill="#a76a2c" stroke="none"/>
      <path d="M-8 -5 l3 -1 m6 -.7 2 .7" stroke="#ffd482" fill="none"/>
    </g>
  {/if}
  {#if oil>0}<g opacity={oil}>
    <path d="M-8 -4.7 q3 -1.5 5 -1.9" fill="none" stroke={roast>.6?'#ffd88b':'#f6c653'} stroke-width="1.9"/>
    <path d="m4 -.5 1.65 -.6 m-10 5 1.4 1" stroke={roast>.6?'#8f5c2c':'#756540'} stroke-width="1.15" opacity={step===10?ease(p,.33,.68):1}/>
  </g>{/if}
{/snippet}

{#snippet tray(roast:number)}
  {@render roastingPan(0)}
  {#if step===10}
    {@const coverage=ease(p,.047,.145)}
    <path d="M94 118 q31 -6 46 -.6 t57 -2" fill="none" stroke="#d7b34e" stroke-width="3.4" pathLength="1" stroke-dasharray="{coverage} 2" opacity={.88*(1-ease(toss,.05,.79))}/>
  {/if}
  {#each cubes as c (c.i)}
    {@const arc=step===10?Math.max(0,Math.sin(toss*4*Math.PI-.14*(c.col%3)))*Math.sin(Math.PI*toss):0}
    {@const settle=ease(toss,.02,.84)}
    {@const wet=step===10?Math.max((c.row===1?.85:.06)*ease(p,.038+c.col*.015,.069+c.col*.015),ease(toss,.1+c.col*.04,.6+c.col*.038)):1}
    <g transform="translate({c.x+(2.5-c.col)*4.1*(1-settle)+6*arc} {c.y-22*arc}) rotate({c.a-15*(1-settle)+(c.i%2?42:-42)*arc}) scale(.89 {(.89-.1*arc)})">{@render cube(c.i,wet,roast)}</g>
  {/each}
{/snippet}

{#snippet shakerPass(t:number,x:number,pepper:boolean)}
  {#if t>0 && t<1}
    <g opacity={ease(t,0,.09)-ease(t,.78,1)}>{@render shaker(x,pepper,t)}</g>
    {#each saltSites as s (s.i)}
      {@const f=part(t,.14+s.i*.022,.43+s.i*.022)}
      {#if f>0 && f<1}<ellipse cx={x+mix(s.x*4,s.x*41,f)} cy={mix(66,117+18*s.y,f*f)} rx="1.25" ry=".93" fill={pepper?'#504137':'#fff9e6'} stroke={pepper?'#504137':'#ad986d'} stroke-width=".45"/>{/if}
    {/each}
  {/if}
{/snippet}

{#snippet topping(i:number,t:number)}
  {#if t>0}<g transform="scale({Math.sqrt(t)} {t})">
    <path d={i%2?'M-10 -5 Q-11 -7 -6 -7 Q-2 -10 3 -7 Q10 -8 12 -4 Q12 -2 8 -.3 Q8 2 5 2 L4 5 Q2 7 1 3 Q1 .4 -3 .8 Q-9 1 -9 -2Z':'M-11 -5 Q-6 -10 -1 -8 Q4 -9 8 -6 Q14 -5 10 -2 Q7 -1 5 -1 Q1 1 -2 0 Q-6 -.5 -7 4 Q-10 5 -9 1Z'} fill={red} stroke="#983d29" stroke-width=".85"/>
    <path d="M-6 -5.3 q2.9 -2.7 5 -1.3 m2.4 1 2 .4" stroke="#dc8254" fill="none" stroke-width="1.1"/>
  </g>{/if}
{/snippet}

{#snippet plated(dish:number,sauce:number)}
  <g transform="translate({dishes[dish]} 142) scale(.87 1.08)">{@render plate()}</g>
  {#each cubes as c (c.i)}
    {#if c.dish===dish}
      {@const at=Math.max(0,(c.px-dishes[dish]+17)/54)+.05*Math.abs(c.row-1)}
      {@const coated=ease(sauce,at,at+.18)}
      <g transform="translate({c.px} {c.py}) rotate({c.a}) scale(.98)">{@render cube(c.i,1,1)}{@render topping(c.i,coated)}</g>
    {/if}
  {/each}
{/snippet}

{#if step===10}
  <g transform="translate({7*wave} {-5*Math.abs(wave)}) rotate({6*wave} 160 117)">{@render tray(0)}</g>
  <g transform="translate({-65+115*ease(p,.038,.129)} -1)">{@render oilBottle(part(p,0,.68))}</g>
  {@render shakerPass(part(p,.178,.366),124,false)}
  {@render shakerPass(part(p,.324,.509),190,true)}
{:else if step===11}
  {@const set=ease(p,.015,.15)}
  {@const insert=ease(p,.15,.28)}
  {@const close=ease(p,.28,.385)}
  {@const roast=ease(p,.395,.722)}
  {@const open=ease(p,.719,.805)}
  {@const pull=ease(p,.807,.914)}
  {@const leave=ease(p,.893,.991)}
  {@const depth=insert-pull}
  {@const onRack=set===1 && leave===0}
  {@const cy=117+32*(set-leave)-42*depth}
  {#snippet roastingTray()}
    <g transform="translate(160 {cy}) scale({1-.18*(set-leave)-.13*depth} {1-.30*(set-leave)-.30*depth}) translate(-160 -117)">{@render tray(roast)}</g>
  {/snippet}
  <g opacity={set-leave}><KitchenOven heat={1} setting="200°C" timing="40–50 min" door={1-close+open}>
    {#if onRack}{@render roastingTray()}{/if}
  </KitchenOven></g>
  {#if !onRack}{@render roastingTray()}{/if}
  {#if pull>0}<g opacity={.68*pull}>{@render steam(141,cy-26,p)}</g>{/if}
{:else if step===12}
  {@const set=ease(p,.01,.23)}
  {@const side=ease(p,.45,.58)}
  {@const first=ease(p,.18,.27)-ease(p,.44,.53)}
  {@const second=ease(p,.55,.64)-ease(p,.82,.92)}
  {@const away=ease(p,.84,.985)}
  {@const cx=160+(-16+32*side)*set}
  {@const cy=117-55*set-20*away}
  {@const size=1-.49*set}
  {@const angle=22*(second-first)}
  {#each dishes as x (x)}<g opacity={set} transform="translate({x} 142) scale(.87 1.08)">{@render plate()}</g>{/each}
  <g opacity={1-away} transform="translate({cx} {cy}) rotate({angle}) scale({size}) translate(-160 -117)">{@render roastingPan(0)}</g>
  {#each cubes as c (c.i)}
    {@const start=(c.dish?.574:.222)+c.row*.024+(c.dish?5-c.col:c.col)*.01}
    {@const slide=ease(p,start,start+.072)}
    {@const fall=part(p,start+.072,start+.187)}
    {@const source=pose(mix(c.x,c.dish?250:68,slide),mix(c.y,132,slide),cx,cy,size,angle)}
    <g transform="translate({mix(source[0],c.px,fall)} {mix(source[1],c.py,fall*fall)}) rotate({c.a+angle*(1-fall)+15*Math.sin(Math.PI*fall)}) scale({mix(size*.89,.98,fall)})">{@render cube(c.i,1,1)}</g>
  {/each}
{:else if step===13}
  {@const clock=part(p,.02,.985)*2}
  {@const current=Math.min(1,Math.floor(clock))}
  {@const t=clock-current}
  {@const dip=ease(t,.014,.15)-ease(t,.18,.32)}
  {@const transit=ease(t,.22,.46)-ease(t,.815,1)}
  {@const ladled=ease(t,.12,.19)-ease(t,.48,.78)}
  {@const drizzle=part(t,.515,.765)}
  {@const tip=ease(t,.41,.50)-ease(t,.78,.85)}
  {@const tx=dishes[current]-27+54*drizzle}
  {@const sx=mix(160,tx+8,transit)}
  {@const sy=mix(43+18*dip,94,transit)-9*Math.sin(Math.PI*transit)}
  {@render plated(0,part(clock,.515,.765))}
  {@render plated(1,part(clock,1.515,1.765))}
  <g transform="translate(160 61) scale(.60 .64)">{@render bowl()}
    <ellipse rx={62-4*(current+drizzle)} ry={13.5-1.6*(current+drizzle)} fill={red} stroke="none"/>
    {#each pulp as s (s.i)}<path d="M-2.8 .5q2.9 -2.2 5 -1" transform="translate({s.x*50} {s.y*9})" stroke="#df8257" stroke-width="1.7"/>{/each}
  </g>
  {@const head=part(t,.47,.515)}
  {@const tail=part(t,.745,.79)}
  {#if head>tail}<path d="M{sx-7} {sy+5} Q{tx-2} {sy+14} {tx} 128" stroke={red} stroke-width="4.6" pathLength="1" stroke-dasharray="{head-tail} 2" stroke-dashoffset={-tail}/>{/if}
  <g transform="translate({sx} {sy}) rotate({25-51*tip}) scale(.88)" opacity={1-ease(p,.966,.999)}>{@render spoon()}
    {#if ladled>0}<ellipse rx={12*Math.sqrt(ladled)} ry={4*ladled} transform="rotate(-20)" fill={red} stroke="none"/>{/if}
  </g>
{:else if step===14}
  {@const cross=ease(p,.37,.48)}
  {@const gone=ease(p,.75,.86)}
  {@const lipX=mix(82,238,cross)}
  {@const tilt=ease(p,.02,.13)-ease(p,.74,.84)}
  {#each dishes as x,d (x)}
    <g transform="translate({(d?4:-4)*serving} {11*serving}) rotate({(d?3:-3)*serving} {x} 142)">
      {@render plated(d,1)}
      {#each parsley as s (s.i)}
        {@const at=(d?.48:.078)+.007*s.i}
        {@const fall=part(p,at,at+.13)}
        {#if fall>0}<g transform="translate({mix(x+s.x*3,x+s.x*33,fall)} {mix(66,131+s.y*14,fall*fall)}) rotate({s.angle+65*fall}) scale(.68)">{@render chopped()}</g>{/if}
      {/each}
    </g>
  {/each}
  {#if gone<1}<g opacity={1-gone} transform="translate({lipX+12*gone} {66-18*gone}) rotate({29*tilt}) scale(.46) translate(-64 0)">{@render bowl()}
    {#each parsley as s (s.i)}
      {#if s.i/parsley.length>=(part(p,.078,.36)+part(p,.48,.75))/2}<g transform="translate({43*s.x} {7*s.y}) rotate({s.angle}) scale(1.3)">{@render chopped()}</g>{/if}
    {/each}
  </g>{/if}
{/if}
