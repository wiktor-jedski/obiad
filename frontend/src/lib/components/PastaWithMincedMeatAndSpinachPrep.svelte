<svelte:options namespace="svg" />

<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import BoxGrater from './BoxGrater.svelte';
  import { board, ease, mix, part, sieve } from './ZucchiniKitchen.svelte';
  import { spinach } from './ChickenGratinFood.svelte';
  import { shower, towel } from './RatatouilleFood.svelte';
  import { wetMark } from './TarbesSaladFood.svelte';
  import { shavings, strands } from './PastaWithMincedMeatAndSpinachFood.svelte';
  let { step, progress:p }: {step:number;progress:number} = $props();
  const id=$props.id();
  const leaves=[[-28,3,28],[-17,-8,-56],[3,-7,14],[22,-7,52],[30,4,-43],[12,7,28],[-7,6,-18]];
  const rows=[0,1,2,3,4,5], columns=[0,1,2,3,4,5,6,7,8,9];
  const x0=99, y0=87, w=10.6, h=10;
</script>

{#snippet pile(wet:number)}
  {#each leaves as l,i (l)}
    <g transform="translate({151+l[0]} {118+l[1]}) rotate({l[2]}) scale(1.13)">
      {@render spinach(0)}
      {#if wet>0}<g opacity={wet}>{@render wetMark(i%2 ? -4 : 4,-4)}</g>{/if}
    </g>
  {/each}
{/snippet}

{#snippet rinse()}
  {@const water=ease(p,.08,.2)-ease(p,.74,.85)}
  {@const sway=18*Math.sin(part(p,.14,.79)*Math.PI*2)}
  <ellipse cx="156" cy="165" rx="103" ry="21" fill="#baccc8" stroke="#819a99" />
  <ellipse cx="156" cy="165" rx="93" ry="15" fill="#8fa9ac" stroke="#6e8d91" />
  <ellipse cx="149" cy="168" rx="12" ry="4" fill="#647e81" stroke="#ccdcce" />
  {#each [-33,-17,0,17,31] as dx,i (dx)}
    {@const f=(p*4+i*.22)%1}
    <path d="M{153+dx+sway} {140+f*20} q-2 5 0 7 q3 -.5 0 -7Z" fill="#b2ddde" stroke="#81b5be" stroke-width=".7" opacity={Math.sin(Math.PI*f)*(ease(p,.17,.27)-ease(p,.84,.96))} />
  {/each}
  <g transform="translate({153+sway} 116)">{@render sieve()}
    <g transform="scale(1 .87) translate(-151 -123)">{@render pile(ease(p,.12,.43))}</g>
  </g>
  {@render shower(154,31,66,water)}
  <path d="M145 108 l-4 -5 m15 4 2 -6 m4 7 4 -3" fill="none" stroke="#d8ede2" stroke-width="2.3" opacity={water} />
{/snippet}

{#snippet drying()}
  {@const a=ease(p,.09,.26)-ease(p,.32,.44)}
  {@const b=ease(p,.48,.64)-ease(p,.71,.85)}
  {@const move=ease(p,.32,.49)}
  {@const dry=.45*ease(p,.24,.31)+.55*ease(p,.62,.70)}
  {@render board()}{@render pile(1-dry)}
  <g transform="translate({127+42*move+113*ease(p,.81,.99)} {65+47*(a+b)-53*ease(p,.81,.99)}) rotate({-8+12*move}) scale(.88 {1-.30*(a+b)})" opacity={1-ease(p,.86,.99)}>{@render towel(dry)}</g>
{/snippet}

{#snippet chop()}
  {@const along=part(p,.035,.337)*(rows.length-1)}
  {@const across=part(p,.44,.924)*(columns.length-1)}
  {@const ri=Math.min(rows.length-2,Math.floor(along))}
  {@const ci=Math.min(columns.length-2,Math.floor(across))}
  {@const pr=along-ri}
  {@const pc=across-ci}
  {@const nCols=Math.min(columns.length-1,Math.floor(across+.51))}
  {@const turn=ease(p,.355,.435)}
  {@const away=ease(p,.925,.99)}
  {@const row=ri+ease(pr,.72,1)}
  {@const col=ci+ease(pc,.72,1)}
  {@const rowDown=ease(pr,.04,.48)-ease(pr,.55,.88)}
  {@const colDown=ease(pc,.04,.48)-ease(pc,.55,.88)}
  {@render board()}
  <defs>
    <g id="{id}-leaves">{@render pile(0)}</g>
    {#each rows as r (r)}<clipPath id="{id}-row{r}"><rect x={x0} y={y0+r*h} width={columns.length*w} height={h} /></clipPath>{/each}
    {#each columns as c (c)}<clipPath id="{id}-col{c}"><rect x={x0+c*w} y="60" width={w} height="110" /></clipPath>{/each}
    <clipPath id="{id}-rest"><rect x={x0+nCols*w} y="60" width={(columns.length-nCols)*w} height="110" /></clipPath>
  </defs>
  {#each rows as r (r)}
    {@const separated=Math.min(1,Math.max(0,along-r-.48)*4)}
    {@const dy=-(rows.length-1-r)*2.1*separated}
    <g transform="translate(0 {dy})">
      {#each columns as c (c)}
        {#if c<nCols}
          {@const split=ease(across-c,.49,.88)}
          {@const dx=(-(columns.length-1-c)*3.2-(r%3)*1.8)*split}
          {@const drift=(((r+2*c)%5)-2)*1.7*split}
          {@const twist=(((r*31+c*17)%73)-36)*split}
          <g transform="translate({dx} {drift}) rotate({twist} {x0+(c+.5)*w} {y0+(r+.5)*h})" clip-path="url(#{id}-col{c})">
            <use href="#{id}-leaves" clip-path="url(#{id}-row{r})" />
          </g>
        {/if}
      {/each}
      <g clip-path="url(#{id}-rest)"><use href="#{id}-leaves" clip-path="url(#{id}-row{r})" /></g>
    </g>
  {/each}
  {#if away<1}
    {@const x=mix(98,x0+(col+1)*w+8*(1-colDown),turn)+19*away}
    {@const y=mix(y0+(row+1)*h-23*(1-rowDown),146-20*(1-colDown),turn)}
    <g opacity={1-away}><ChefKnife transform="translate({x} {y}) rotate({-16-90*turn+24*away}) scale({1.34-.43*ease(p,.337,.385)}) translate(48 22)" /></g>
  {/if}
{/snippet}

{#snippet grate()}
  {@const time=part(p,.05,.80)*6}
  {@const pass=Math.min(5,Math.floor(time))}
  {@const phase=time-pass}
  {@const down=ease(phase,.04,.64)-ease(phase,.7,1)}
  {@const used=(pass+ease(phase,.10,.65))/6}
  {@const away=ease(p,.83,.98)}
  {@render board()}
  <g transform="translate({98*away} {-140*away})" opacity={1-away}>
    <BoxGrater />
    {#if used<1}
      {@const length=51*(1-used)}
      <g transform="translate({176-18*down} {65+51*down}) rotate(9)">
        <path d="M0 -7 q-2 -3 -6 -3 h{-length*.83} q-5 0 -5 5 v10 q0 6 6 6 L-2 9Z" fill="#e9ddbb" stroke="#ac9c7d" />
        <path d="M0 -7 l-2 16 -9 3 -1 -16Z" fill="#fff2d6" stroke="#c6b595" stroke-width="1.2" />
        <path d="M-12 -4 l{-length*.73} 1.5" fill="none" stroke="#fff8e6" stroke-width="2" />
      </g>
    {/if}
  </g>
  {#each strands as s (s.i)}
    {@const batch=Math.floor(s.i/7)}
    {@const born=batch+.16+(s.i%7)*.055}
    {@const fall=part(time,born,born+.40)}
    {#if time>born}
      <g transform="translate({mix(149+12*s.x,157+38*s.x,fall)} {mix(140+2*s.y,153+8*s.y-4*(1-s.x*s.x),fall*fall)}) rotate({s.angle+40*(1-fall)}) scale(.93)">{@render shavings(s.i)}</g>
    {/if}
  {/each}
{/snippet}

{#if step===3}{@render rinse()}{:else if step===4}{@render drying()}{:else if step===5}{@render chop()}{:else if step===14}{@render grate()}{/if}
