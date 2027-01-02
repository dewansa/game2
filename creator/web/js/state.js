// Shared editor state. sp is the space being edited: 'w' for the island, or 'OBJECTID:FLOOR' for a floor plan.
import {SIZE} from './store.js';
export const A={sp:'w',cam:{x:SIZE/2,y:SIZE/2,z:.16},cams:{},sel:[],tool:'select',opt:{snap:true},show:{zones:true,notes:true,names:true,paths:true},w:0,h:0,dpr:1};
