/* Get user to input 
a number using prompt("Enter a number:"). check if the number is a multiple of 5 or not.*/
//alert("ma");
let num = prompt("Enter a number:");

if(num % 5 === 0) {
    console.log(num,"is multiple of 5");
} else {
    console.log(num,"donot divisibleby 5");
}
//console.log("num",num);