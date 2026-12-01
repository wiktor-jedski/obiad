<svelte:options namespace="svg" />
<script lang="ts">
  import { ease, part, mix } from './ZucchiniKitchen.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { fork, measuringCup } from './CarbonaraFood.svelte';
  import { steam, thermometer } from './ChickenCouscousTools.svelte';
  import { stream } from './OssobucoFood.svelte';
  import { plate } from './PierogiFood.svelte';
  import { prepared, breasts, breast, bites, cuts, strand, oven, teriyaki } from './TeriyakiChickenCasseroleFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const start=[[48,94],[91,105]];
  const h=[78,98,113,126,139,157], jag=[0,-2,2,-3,3,0];
  const band=(n:number)=>[...h.map((y,i)=>`${cuts[n]+jag[i]},${y}`),...h.map((y,i)=>`${cuts[n+1]+jag[i]},${y}`).reverse()].join(' ');
  const contacts=[[189,133],[154,122],[117,121]];
  const bx=(b:number,x:number)=>breasts[b][0]+.8*(x-153);
  const by=(b:number,y:number)=>breasts[b][1]+.8*(y-122);
  const destX=(b:number,n:number)=>breasts[b][0]+30-31*n;
  const mist=Array.from({length:24},(_,i)=>({i, phase:(i*.137)%1,spread:(i%7-3)*3.2}));
</script>

{#snippet roastDish(cook:number)}
  {@render prepared(id,1,1,1)}
  {#each breasts as at,i (at)}<g transform="translate({at[0]} {at[1]}) scale(.8) translate(-153 -122)">{@render breast(id+'-b'+i,1,cook)}</g>{/each}
{/snippet}

{#if step===2}
  {@const sweep=part(p,.12,.81)}
  {@const jet=ease(p,.08,.15)-ease(p,.81,.87)}
  {@const leave=ease(p,.84,.99)}
  {@const x=57+171*sweep}
  {@const y=65-4*Math.sin(sweep*Math.PI*4)}
  {@render prepared(id,ease(p,.125,.86))}
  {#if jet>0}<g fill="#f2d394" stroke="#bca371" stroke-width=".45" opacity={jet}>
    {#each mist as m (m.i)}
      {@const f=(p*7+m.phase)%1}
      <ellipse cx={x+(17+m.spread)*f} cy={y+44*f*f+(m.i%4-1.5)*7*f} rx={.8+1.35*f} ry={.65+.65*f} opacity={.95-.25*f}/>
    {/each}
  </g>{/if}
  <g transform="translate({x+32*leave} {y-16*leave}) rotate(29)" opacity={1-leave}>
    <path d="M-48 -10h30q7 1 11 6v8q-5 5 -11 6h-30q-5 0 -5 -5V-5q0 -5 5 -5Z" fill="#8ba99a" stroke="#61786b"/>
    <path d="M-47 -9v17m28 -15v15" fill="none" stroke="#cfd9be" stroke-width="2"/>
    <path d="M-35 -6q9 5 7 9q-3 5 -8 2q-5 -3 1 -11Z" fill="#f6cf70" stroke="#a58d4c" stroke-width="1"/>
    <path d="M-8 -5h6v10h-6Z" fill="#d5d9c8"/><path d="M-3 -5h5v7h-5Z" fill="#6b7978"/><circle cx="2" cy="1" r="1.3" fill="#384447" stroke="none"/>
  </g>
{:else if step===9}
  {@const zoom=ease(p,.43,.55)}
  {@const size=mix(.63,1,zoom)}
  {@const cx=mix(213,160,zoom)}
  {@const cy=mix(136,118,zoom)}
  {@const fill=part(p,.54,.99)}
  {@const a=ease(fill,.12,.35)}
  {@const b=ease(fill,.65,.89)}
  {@const sweep=ease(fill,.37,.62)}
  {@const spout=mix(96,189,sweep)}
  {@const tilt=ease(fill,.02,.14)-ease(fill,.34,.43)+ease(fill,.57,.67)-ease(fill,.87,.96)}
  {@const flow=ease(fill,.11,.165)-ease(fill,.31,.36)+ease(fill,.645,.69)-ease(fill,.84,.89)}
  {#if zoom<1}<g transform="translate({70-149*zoom} {102-16*zoom}) scale(.97 1.19)" opacity={1-zoom}>{@render plate()}</g>{/if}
  <g transform="translate({cx} {cy}) scale({size}) translate(-160 -118)">{@render prepared(id,1,ease(a,.18,.99),ease(b,.18,.99))}</g>
  {#each breasts as at,i (at)}
    {@const move=ease(p,i?.271:.064,i?.407:.196)}
    {@const x=mix(start[i][0],cx+size*(at[0]-160),move)}
    {@const y=mix(start[i][1],cy+size*(at[1]-118),move)-25*Math.sin(move*Math.PI)}
    <g transform="translate({x} {y}) scale({mix(.49,.8*size,move)}) translate(-153 -122)">{@render breast(id+'-raw'+i,i?b:a,0)}</g>
    {#if p<(i?.437:.226) && p>=(i?.227:0)}
      {@const dip=ease(p,i?.227:0,i?.269:.062)-ease(p,i?.408:.197,i?.437:.226)}
      <g transform="translate({x-1} {y+1-22*(1-dip)}) scale(.79)" opacity={.4+.6*dip}>{@render tongs(1-dip)}</g>
    {/if}
  {/each}
  {#if p>=.54 && fill<1}<g opacity={ease(fill,0,.06)-ease(fill,.95,1)}>
    {@render stream(spout,61,spout, mix(101,105,sweep),teriyaki,5,flow)}
    <g transform="translate({spout} 61) rotate({-62*tilt}) scale(.68) translate(27 25)">{@render measuringCup(1-.5*a-.5*b,teriyaki)}</g>
  </g>{/if}
{:else if step===10}
  {@const load=ease(p,.02,.24)}
  {@const shut=ease(p,.245,.37)-ease(p,.57,.69)}
  {#snippet food()}{@render roastDish(ease(p,.37,.57))}{/snippet}
  {@render oven(load,1-shut,'~35 min',food)}
  {#each breasts as at,i (at)}
    {@const check=i?part(p,.835,.98):part(p,.685,.835)}
    {@const insert=ease(check,.02,.45)-(i?0:ease(check,.74,.995))}
    {#if insert>0}<g transform="translate({160+.52*(at[0]-12-160)} {99+.52*(at[1]-5-118)}) scale(.94) translate(-171 -134)">{@render thermometer(.68+.19*insert,'74°C')}</g>{/if}
  {/each}
{:else if step===12}
  {@const load=1-ease(p,.03,.225)}
  {@const time=6*part(p,.24,.944)}
  {@const n=Math.min(5,Math.floor(time))}
  {@const b=Math.floor(n/3)}
  {@const g=n%3}
  {@const f=time-n}
  {@const pull=ease(f,.17,.63)}
  {@const reset=ease(f,.67,1)}
  {@const next=Math.min(5,n+1)}
  {@const nextB=Math.floor(next/3)}
  {@const nextG=next%3}
  {#snippet tornDish()}
    {@render prepared(id,1,1,1)}
    <defs><g id="{id}-whole">{@render breast(id+'-roast',1,1)}</g>
      {#each contacts as _,j (j)}<clipPath id="{id}-band{j}"><polygon points={band(j)}/></clipPath>{/each}
    </defs>
    {#each breasts as at,bi (at)}
      {#each contacts as contact,j (contact)}
        {@const tug=ease(time-bi*3-j,.17,.63)}
        {@const expose=ease(tug,.06,.65)}
        {#if expose<1}<g transform="translate({at[0]+12*tug} {at[1]-4*tug}) scale(.8) translate(-153 -122)" opacity={1-expose}>
          <use href="#{id}-whole" clip-path="url(#{id}-band{j})"/>
        </g>{/if}
      {/each}
    {/each}
    {#each bites as s (s.i)}
      {@const pull=ease(time-s.b*3-s.group,.17,.68)}
      {#if pull>0}
        {@const at=contacts[s.group]}
        {@const fan=ease(pull,.03,.99)}
        <g transform="translate({mix(bx(s.b,at[0])+4*(s.row%2),s.x,fan)+11*Math.sin(pull*Math.PI)} {mix(by(s.b,at[1])+2*(s.row-2),s.y,fan)-6*Math.sin(pull*Math.PI)}) rotate({s.angle*fan}) scale(.78)" opacity={ease(pull,.06,.65)}>{@render strand(0)}</g>
      {/if}
    {/each}
  {/snippet}
  {@render oven(load,1,'~35 min',tornDish)}
  {#if p>.205 && p<.99}
    {@const reach=ease(p,.205,.25)-ease(p,.944,.99)}
    {@const lift=20*(1-reach)+14*Math.sin(Math.PI*reset)}
    {@const x=mix(mix(bx(b,contacts[g][0]),destX(b,g)+8,pull)+11*Math.sin(pull*Math.PI),bx(nextB,contacts[nextG][0]),reset)}
    {@const y=mix(mix(by(b,contacts[g][1]),91,pull)-6*Math.sin(pull*Math.PI),by(nextB,contacts[nextG][1]),reset)}
    <g transform="translate({mix(bx(b,contacts[g][0]-16)-9*pull,bx(nextB,contacts[nextG][0]-16),reset)} {mix(by(b,contacts[g][1])-2,by(nextB,contacts[nextG][1])-2,reset)-lift}) rotate(-57) scale(.79)" opacity={reach}>{@render fork()}</g>
    <g transform="translate({x} {y-lift}) rotate({9+9*pull}) scale(.82)" opacity={reach}>{@render fork()}</g>
  {/if}
  {#if load<.4}<g opacity={.56*(1-load)}>{@render steam(170,79,p)}</g>{/if}
{/if}
