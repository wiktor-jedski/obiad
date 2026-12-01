<svelte:options namespace="svg" />
<script lang="ts">
  import ChefKnife from './ChefKnife.svelte';
  import SnertSlices from './SnertDutchSplitPeaSoupSlices.svelte';
  import { whole } from './RatatouilleFood.svelte';
  import { carrot } from './BeefStewFood.svelte';
  import { zucchini, board, part, mix, ease } from './ZucchiniKitchen.svelte';
  import { food } from './VegetarianCasseroleFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const id=$props.id();
  const three=[99,125,151], two=[105,143];
  type Crop='garlic'|'carrot'|'celery'|'courgette';
  const counts={garlic:5,carrot:9,celery:15,courgette:7};
</script>

{#snippet source(kind:Crop,w:number)}
  {#if kind==='garlic'}<g transform="scale({w/46} .41) translate(29 0) rotate(-90)">{@render whole('garlic')}</g>
  {:else if kind==='carrot'}<g transform="scale({w/141} .65)">{@render carrot()}</g>
  {:else if kind==='celery'}<g transform="scale({w/126} 1.16)"><SnertSlices kind="celery" progress={0}/></g>
  {:else}<g transform="scale({w/88} 1.14) translate(-7 0)">{@render zucchini()}</g><path d="M.8 -7q3 7 0 15" fill="none" stroke="#9fb97a" stroke-width="2"/>{/if}
{/snippet}

{#snippet batch(kind:Crop,x:number,w:number,rows:number[],t:number,showKnife:boolean)}
  {@const n=counts[kind]}
  {@const total=(n-1)*part(t,.035,.94)}
  {@const k=Math.min(n-2,Math.floor(total))}
  {@const beat=total-k}
  {@const fromY=83}
  {@const travel=rows[rows.length-1]+16-fromY}
  <defs><g id="{id}-{kind}-source">{@render source(kind,w)}</g></defs>
  {#each rows as row,r (row)}
    {@const contact=.08+.59*((row+5)-fromY)/travel}
    {@const cuts=k+Number(beat>=contact)}
    {@const pieces=cuts===n-1?n:cuts}
    <g transform="translate({x} {row})">
      {#if pieces<n}
        <clipPath id="{id}-{kind}-left{r}"><rect x={pieces*w/n} y="-23" width={w*(1-pieces/n)+1} height="47"/></clipPath>
        <use href="#{id}-{kind}-source" clip-path="url(#{id}-{kind}-left{r})"/>
      {/if}
      {#each Array(n) as _,j (j)}
        {#if j<pieces}
          {@const last=Math.min(j,n-2)}
          {@const released=ease(total,last+contact,last+contact+.19)}
          {@const u=(j+.5)/n}
          {@const gap=kind==='celery'?1.9:kind==='courgette'?4.3:kind==='garlic'?2.2:2.4}
          {@const dx=(j===n-1?1:j-n+1)*gap*released}
          {@const y=kind==='celery'?2-6*u:0}
          {@const radius=kind==='garlic'?.38+.59*Math.sin(Math.PI*u):kind==='carrot'?.24+.78*u:kind==='courgette'?.80+.18*u:1}
          <g transform="translate({dx} {(j%2?1.4:-1.4)*released})">
            {#if released<1}
              <clipPath id="{id}-{kind}-seg{r}-{j}"><rect x={j*w/n} y="-22" width={w/n} height="47"/></clipPath>
              <use href="#{id}-{kind}-source" clip-path="url(#{id}-{kind}-seg{r}-{j})" opacity={1-released}/>
            {/if}
            {#if released>0}<g transform="translate({w*u} {y}) rotate({(j%3-1)*6*released}) scale({radius*(kind==='celery'?.48:kind==='courgette'?.88:kind==='carrot'?.54:.61)*(.48+.52*released)} {radius*(kind==='garlic'?1.85:kind==='courgette'?1.27:kind==='celery'?1.12:.94)})" opacity={released}>
              {@render food(kind,j)}
            </g>{/if}
          </g>
        {/if}
      {/each}
    </g>
  {/each}
  {#if showKnife && t<.995}
    {@const down=part(beat,.08,.67)-ease(beat,.71,.88)}
    {@const edge=(1+k+(k<n-2?ease(beat,.88,1):0))*w/n}
    <g opacity={1-ease(t,.94,.995)}><ChefKnife transform="translate({x+edge} {fromY+travel*down}) rotate(-104) scale(.60) translate(48 22)"/></g>
  {/if}
{/snippet}

{@render board()}
{#if step===2}
  {@render batch('carrot',152,111,three,part(p,.40,.99),p>=.40)}
  {@render batch('garlic',77,41,three,part(p,0,.395),p<.395)}
{:else if step===3}
  {@render batch('celery',94,164,two,p,true)}
{:else if step===5}
  {@render batch('courgette',91,158,two,p,true)}
{/if}
