<svelte:options namespace="svg" />
<script lang="ts">
  import WoodenSpoon from './WoodenSpoon.svelte';
  import { burner } from './CarbonaraFood.svelte';
  import { pot, bubbles, stream } from './OssobucoFood.svelte';
  import { spoon, ease, mix, part } from './ZucchiniKitchen.svelte';
  import { plate, steam } from './PierogiFood.svelte';
  import { tin } from './SamlarKariKhmerRedCurryFood.svelte';
  import { paste } from './BeefRendangFood.svelte';
  import { tongs } from './KatsuCoating.svelte';
  import { timer } from './PadThai.svelte';
  import { powderSpoon } from './FlamicheFood.svelte';
  import { tipPose, feedPose } from './PastaWithMincedMeatAndSpinachFood.svelte';
  import { beef, beefSites, batch, vegetables, herbs, nuts, sauce, swirlX, swirlY, simmerRings } from './MassamanBeefCurryFood.svelte';
  let {step,progress:p}:{step:number;progress:number}=$props();
  const four=[[-.62,-.3],[-.20,.43],[.38,-.50],[.66,.35]];
  const creamDose=$derived(step===8?(.5*ease(p,.167,.24)+.5*ease(p,.443,.518)):1);
  const stirring=$derived(step===9?part(p,.40,.91):step===11?part(p,.78,.96):step===12?part(p,.80,.975):0);
  const wave=$derived(.58*Math.sin(Math.PI*4*stirring)*Math.sin(Math.PI*stirring));
  const pasteMix=$derived(step===9?ease(stirring,.07,.82):Number(step>9));
  const cream=$derived(step===11?ease(p,.069,.203):Number(step>11));
  const water=$derived(step===11?ease(p,.299,.415):Number(step>11));
  const spiced=$derived(step===12?ease(p,.282,.835):Number(step>12));
  const heat=$derived(step===8?ease(p,.03,.69):step===13?1-.56*ease(p,.53,.90):.86);
  const color=$derived(sauce(cream,water,spiced,0));
  const spread=$derived(creamDose*(.49+.24*pasteMix+.19*cream+.08*water));
  const heatMarks=$derived(step===8?ease(p,.60,.92):step===9?.56*(1-pasteMix):0);
  const simmer=$derived(step===13?ease(p,.12,.66):0);
</script>

{#snippet creamFromCan()}
  {@const t=2*part(p,.01,.56)}
  {@const k=Math.min(1,Math.floor(t))}
  {@const f=t-k}
  {@const dip=ease(f,.01,.12)-ease(f,.15,.29)}
  {@const over=ease(f,.20,.55)-ease(f,.85,1)}
  {@const fill=ease(f,.11,.21)-ease(f,.57,.79)}
  {@const tip=ease(f,.51,.63)-ease(f,.80,.92)}
  {@const x=mix(55,144+11*k,over)}
  {@const y=mix(43+5*dip,64,over)-9*Math.sin(Math.PI*over)}
  <g opacity={1-ease(p,.53,.63)}><g transform="translate(55 47) scale(.93)">{@render tin('coconut',1-.10*creamDose)}</g>
    <g transform="translate({x} {y}) rotate({-41*tip}) scale(.72)">{@render spoon()}
      {#if fill>0}<ellipse rx={13*Math.sqrt(fill)} ry={4.5*fill} fill="#fff2d6" stroke="#c5b495" stroke-width="1"/>{/if}
    </g>
    {#if f>.57 && f<.80}{@render stream(x-5,y+3,x-4,93,'#fff2d6',5.5,ease(f,.57,.63)-ease(f,.73,.80))}{/if}
  </g>
{/snippet}

{#snippet pastePlate()}
  {@const t=part(p,.016,.403)}
  {#if t<1}<g transform={tipPose(Math.min(t,.81),149,68,51,67)} opacity={1-ease(t,.81,1)}>{@render plate()}</g>{/if}
  {#if pasteMix<1}{#each four as pos,i (pos)}
    <g transform="{feedPose(t,149,68,51,pos[0],pos[1],i/3,swirlX(141+i*10,93+pos[1]*8,wave),swirlY(141+i*10,93+pos[1]*8,wave))} scale({.39+.32*pasteMix} {.49-.26*pasteMix})" opacity={1-pasteMix}>{@render paste()}</g>
  {/each}{/if}
{/snippet}

{#snippet beefLayer()}
  {@const t=step===10?part(p,.012,.39):1}
  {@const turns=step===10?beefSites.length*part(p,.39,.945):beefSites.length}
  {@const k=Math.min(beefSites.length-1,Math.floor(turns))}
  {@const f=turns-k}
  {@const reach=ease(f,0,.24)-ease(f,.71,.89)}
  {@const roll=ease(f,.26,.60)}
  {@const lift=9*Math.sin(Math.PI*roll)}
  {#if t<1}<g transform={tipPose(Math.min(t,.81),152,72,55,67)} opacity={1-ease(t,.81,1)}>{@render plate()}</g>{/if}
  {#each beefSites as b,i (b)}
    {@const flip=ease(turns,i+.26,i+.60)}
    {@const brown=step===10?.35*ease(p,.38,.90)+.65*flip:1}
    {@const coat=step===10?.16*ease(t,.43+.36*i/6,.56+.36*i/6)+.54*flip:.70}
    <g transform="{feedPose(t,152,72,55,(b[0]-160)/81,(b[1]-93)/16,i/6,swirlX(b[0],b[1],wave),swirlY(b[0],b[1],wave))} translate(0 {-9*Math.sin(Math.PI*flip)}) rotate({b[2]+17*Math.sin(Math.PI*flip)+18*wave}) scale({b[3]} {b[3]*(.28+.72*Math.abs(Math.cos(Math.PI*flip)))})">{@render beef(brown,coat)}</g>
  {/each}
  {#if step===10 && p>.37 && p<.98}
    {@const next=beefSites[Math.min(k+1,beefSites.length-1)]}
    {@const travel=ease(f,.79,1)}
    <g transform="translate({mix(beefSites[k][0],next[0],travel)} {mix(beefSites[k][1],next[1],travel)-16*(1-reach)-lift}) rotate({-9+21*Math.sin(Math.PI*roll)}) scale(.67)" opacity={ease(p,.37,.391)-ease(p,.946,.98)}>{@render tongs(1-reach)}</g>
  {/if}
{/snippet}

{#snippet tinPour(t:number,x:number,isWater:boolean)}
  {@const tip=ease(t,.08,.23)-ease(t,.75,.93)}
  {@const left=ease(t,.76,1)}
  {@const level=(isWater?.50:.90)*(1-ease(t,.23,.74))}
  {@const liquid=isWater?'#a6cad0':'#fff0cf'}
  {#if t<1}<g opacity={ease(t,0,.07)-left}>
    <g transform="translate({x-31*left} {54-13*left}) rotate({102*tip}) scale(.93) translate(-19 0)">{@render tin('coconut',isWater?0:level)}
      {#if isWater && level>0}<ellipse rx={15*Math.sqrt(2*level)} ry={2.8*level*2} fill={liquid} stroke="none"/>{/if}
    </g>
    {@render stream(x,54,x+9,93,liquid,isWater?4.7:8,ease(t,.21,.27)-ease(t,.72,.79))}
  </g>{/if}
{/snippet}

{#snippet seasoningSpoons()}
  {@const tam=part(p,.205,.405)}
  {@const sugar=part(p,.375,.522)}
  {@const fish=part(p,.492,.658)}
  {@const drop=ease(tam,.28,.59)}
  {#if tam>0 && tam<1}<g transform="translate({137+23*ease(tam,.59,.98)} 58) rotate({-37*ease(tam,.10,.39)}) scale(.68)" opacity={ease(tam,0,.08)-ease(tam,.65,.98)}>{@render spoon()}</g>{/if}
  {#if tam>0 && stirring<1}<g transform="translate({swirlX(134,93,wave)} {mix(56,swirlY(134,93,wave),drop)}) scale({.72+.35*stirring} {.64-.32*stirring})" opacity={ease(tam,0,.08)*(1-stirring)}><path d="M-13 0q1 -6 7 -6q6 -6 13 -2q8 1 7 6q.5 6 -10 7q-13 2 -17 -5Z" fill="#65412e" stroke="#4e3527" stroke-width="1.3"/><path d="m-7 -2 5 -2m3 3 5 -1" stroke="#a87951" fill="none" stroke-width="1.4"/></g>{/if}
  {#if sugar>0 && sugar<1}<g opacity={ease(sugar,0,.08)}>{@render powderSpoon(sugar,169,94,'#cc9a5d',true)}</g>{/if}
  {#if sugar>0 && stirring<1}<g opacity={ease(sugar,.37,.78)*(1-stirring)}><path d="M160 95q2 -5 5 -4q5 -5 10 1l4 4q-9 4 -19 -1Z" fill="#c99150" stroke="#ac804c" stroke-width=".9"/><path d="m165 93 1 0m3 2 2 -1m1 -2 1 .2" stroke="#f1cc93" stroke-width="1.3"/></g>{/if}
  {#if fish>0 && fish<1}<g opacity={ease(fish,0,.08)-ease(fish,.82,1)}>
    <g transform="translate(196 56) rotate({-38*ease(fish,.13,.43)}) scale(.67)">{@render spoon()}<ellipse rx={12*(1-ease(fish,.35,.72))} ry={4*(1-ease(fish,.35,.72))} fill="#a96e38" stroke="none"/></g>
    {@render stream(190,60,189,92,'#ad773f',3.3,ease(fish,.31,.42)-ease(fish,.70,.79))}
  </g>{/if}
{/snippet}

{@render burner(160,177,heat)}
{@render pot(water===1?color:'#796954')}
{#if spread>0 && water<1}<ellipse cx="160" cy="93" rx={94*spread} ry={22*spread} fill={step<10?`rgb(${251-101*pasteMix} ${237-168*pasteMix} ${201-158*pasteMix})`:color} stroke="none"/>{/if}
{#if heatMarks>0}{@render bubbles(p,160,93,40,9,heatMarks*.80)}{/if}
{#if step===8}{@render creamFromCan()}{/if}
{#if step===9}{@render pastePlate()}{/if}
{#if step>=10}{@render beefLayer()}{/if}
{#if step===11}
  {@const c=part(p,.008,.248)}
  {@const w=part(p,.248,.466)}
  {@render tinPour(c,134,false)}
  {#if w>0}{@render tinPour(w,192,true)}{/if}
  {#if cream>0 && stirring<1}<g fill="none" stroke="#ffe0ac" stroke-width="2.3" opacity={.88*cream*(1-stirring)}><path d="M127 94q9 -5 19 -.5t18 1m-28 4q6 3 15 1" transform="translate({5*wave} {2*wave})"/></g>{/if}
{/if}
{#if step>11 || (step===11 && p>.449)}{@render batch(vegetables,step===11?part(p,.449,.785):1,152,69,53,0,wave)}{/if}
{#if step>=12}
  {@render batch(herbs,step===12?part(p,0,.249):1,154,60,44,0,wave)}
  {#if step===12}{@render seasoningSpoons()}{/if}
  {#if step===13 || p>.632}<g opacity={step===13?.75:1-.25*stirring}>{@render batch(nuts,step===12?part(p,.632,.822):1,150,58,42,0,wave)}</g>{/if}
{/if}
{#if simmer>0}{@render simmerRings(p,simmer)}{/if}
{#if step!==8 || heatMarks>0}<g transform="translate(158 70)">{@render steam(p,step===8?.35*heatMarks:step===13?.28+.60*simmer:.36)}</g>{/if}
{#if stirring>0 && stirring<1}
  {@const down=ease(stirring,0,.105)-ease(stirring,.86,1)}
  {@const theta=part(stirring,.08,.90)*Math.PI*4}
  <g opacity={Math.min(1,down*4)}><WoodenSpoon x={160+48*Math.sin(theta)} y={93+7*Math.cos(theta)-29*(1-down)} angle={24+17*Math.sin(theta)}/></g>
{/if}
{#if step===9 && stirring>0}<g opacity={ease(stirring,0,.11)}>{@render timer('1 min',stirring)}</g>{/if}
