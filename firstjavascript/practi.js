let items = [250,654,650,900,230];
for(let val of items){

console.log(items);
}
// let i = 0;
// for (let val of items) {
//     let offer = val / 10;
//     items[i] = items[i] - offer;
//     console.log(`value after offer = ${items[i]}`);
//     i++; 
// }
for ( let i = 0; i< items.length; i++){
    let offer = items[i]/10;
     items[i] -= offer;
}

console.log(items);