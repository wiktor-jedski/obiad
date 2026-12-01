<svelte:options namespace="svg" />
<script module lang="ts">
  import { sites } from './MejadraKitchen.svelte';
  import { spice, onionBit } from './LambRoganJoshFood.svelte';
  import { meat } from './BlackBeanMeatStewFeijoadaFood.svelte';
  import { fillet } from './BeefWellingtonFood.svelte';
  import { plum } from './MediterraneanPastaSaladFood.svelte';
  import { casserole, oil, fond } from './BeefBourguignonFood.svelte';

  export { joint, sausage, bean, aromatic, onion, fat, gravy, seasonedBase, solids, beanLayer, wholeJoint };
  export const mince = sites(55);
  // Drop the beans into the sauce around the joint, not through the top of the beef.
  export const beans = [[-75,-7],[-59,-12],[-66,-5],[-81,0],[-55,-4],[-70,3],[-59,7],[-77,7],[-49,11],[-63,12],[-36,12],[-47,16],[-24,16],[-12,12],[-6,18],[9,14],[18,18],[30,12],[40,16],[52,10],[60,14],[71,8],[77,2],[60,3],[69,-3],[55,-6],[77,-7],[61,-12],[48,-14],[-48,-13]]
    .map(([x,y],i)=>({x:x/83,y:y/17,angle:(i*37)%85-42,i}));
  export const tomatoes = [[-52,-5,60],[-30,10,-70],[-5,-10,62],[24,4,70],[54,-7,63],[61,9,-65]];
  export const links = [[-68,-4,-15],[-47,9,16],[-24,-12,6],[9,14,-7],[39,-12,13],[68,3,-11]];
  export const wholeSpices = [
    ['cinnamon',-17,1,-7],['bay',32,-10,20],['bay',-43,11,-21],['bay',68,1,16],
    ['ancho',-56,-4,-18],['ancho',28,8,7], ...sites(6).map(s=>['clove',s.x*65,s.y*13,s.angle])
  ].map(([kind,x,y,a],i)=>({kind:String(kind),x:Number(x),y:Number(y),a:Number(a),i}));
  export const spices = ['#b68849','#76523d','#7c8646'];
  export const grains = sites(16);
</script>

{#snippet joint(id:string, sear:number, braise=0)}
  {@render fillet(sear,0,id)}
  {#if braise>0}<g clip-path="url(#{id}-beef)" opacity={braise}>
    <path d="M-64 -25H66V23H-64Z" fill="#8e482d" opacity=".55" stroke="none"/>
    <path d="M-61 -8q14 5 26 -1t28 -5m-48 21q9 -1 16 -5t24 -4m3 6q14 -2 23 -6t29 -3m-14 17q14 -8 31 -8" fill="none" stroke="#c0875c" stroke-width="2.3"/>
    <path d="M-47 10q8 -1 16 -6t18 -6m18 -5 19 -3 10 -4m-20 23 19 -4 9 -5" fill="none" stroke="#643722" stroke-width="1.7"/>
  </g>{/if}
{/snippet}
{#snippet wholeJoint(id:string,braise:number)}<g transform="translate(157 88) scale(.73 .65)">{@render joint(id,1,braise)}</g>{/snippet}
{#snippet sausage(i:number,brown:number)}<g transform="scale(.86 .80)">{@render meat('chorizo',brown)}</g>{/snippet}
{#snippet bean(i:number,stewed=0)}
  <path d="M-7 0Q-7 -4 -3 -5Q2 -6 6 -3Q9 .5 5.5 3.8Q1 6 -2 3.5Q-4 2 -5.5 2.7Q-7 2 -7 0Z" fill={`color-mix(in srgb, ${['#e6c6a5','#dab495','#ecc7ae'][i%3]}, #c29779 ${100*stewed}%)`} stroke="#986852" stroke-width="1"/>
  <path d="m-4 -1 2 -1m1 -1 2 .7m1 3 2 -1m-4 2 1 .3" stroke="#9f6359" fill="none" stroke-width="1.2"/>
{/snippet}
{#snippet aromatic(kind:string)}
  {#if kind==='ancho'}
    <path d="M-13 -2q-4 -7 -8 -6" stroke="#7c7648" stroke-width="3" fill="none"/>
    <path d="M-14 -1q1 -6 6 -5q2 -3 6 -.5q7 -2 12 3q4 4 11 2q-4 6 -12 7q-8 2 -13 1q-9 2 -10 -4Z" fill="#70392e" stroke="#512f28" stroke-width="1.3"/>
    <path d="M-10 -2q6 -3 10 0t11 2m-18 2q5 -3 9 0" fill="none" stroke="#a16149" stroke-width="1.3"/>
  {:else}{@render spice(kind)}{/if}
{/snippet}
{#snippet onion(i:number,soft:number)}<g transform="scale(1 {1-.30*soft})" opacity={1-.24*soft}>{@render onionBit(i,.62*soft)}</g>{/snippet}
{#snippet fat(heat:number,amount:number,red:number)}
  {@render casserole(heat,'#91714c')}
  <g transform="translate(160 93)">{@render oil(amount)}
    {#if red>0}<g opacity={red}><ellipse rx="87" ry="19" fill="#bd702f" stroke="#ca863d" stroke-width="1"/><path d="M-78 -3q12 -8 34 -9m66 24q21 -1 35 -7" fill="none" stroke="#f7c169" stroke-width="2"/>{@render fond(.8)}</g>{/if}
  </g>
{/snippet}
{#snippet gravy(amount:number,water:number,braise:number)}
  {#if amount>0}<g transform="translate(160 {96-3*water}) scale({Math.sqrt(amount)*(.94+.06*water)} {Math.sqrt(amount)*(.82+.18*water)})"><ellipse rx="93" ry="22" fill={`hsl(${10+2*braise} ${62-10*braise}% ${38+3*water-8*braise}%)`} stroke="#873e27" stroke-width="1"/><path d="M-79 -4q11 -7 29 -8m66 28q25 1 43 -5m10 -19 8 3" fill="none" stroke={braise>.5?'#b66a40':'#dd7950'} stroke-width="1.8"/></g>{/if}
{/snippet}
{#snippet seasonedBase(heat:number,water:number,braise:number)}
  {@render fat(heat,1,1)}{@render gravy(1,water,braise)}
  {#each mince as s (s.i)}<g transform="translate({160+84*s.x} {93+17*s.y}) rotate({s.angle}) scale(.67)" opacity={.55-.25*braise}>{@render onion(s.i,1)}</g>{/each}
  {#each wholeSpices as w (w.i)}<g transform="translate({160+w.x} {94+w.y}) rotate({w.a}) scale(.68 {.52-.16*braise})" opacity={1-.27*braise}>{@render aromatic(w.kind)}</g>{/each}
  {#each tomatoes as s (s)}<g transform="translate({160+s[0]} {94+s[1]}) scale({.48+.03*braise} {.37-.14*braise}) rotate({s[2]})" opacity={1-.24*braise}>{@render plum()}</g>{/each}
{/snippet}
{#snippet solids()}
  {#each links as s,i (s)}<g transform="translate({160+s[0]} {93+s[1]}) rotate({s[2]}) scale(.88 .78)">{@render sausage(i,1)}</g>{/each}
{/snippet}
{#snippet beanLayer(cooked:number)}
  {#each beans as s (s.i)}<g transform="translate({160+83*s.x} {93+17*s.y}) rotate({s.angle}) scale(.72 {.68-.09*cooked})">{@render bean(s.i,cooked)}</g>{/each}
{/snippet}
