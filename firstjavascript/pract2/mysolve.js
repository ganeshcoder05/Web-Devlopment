//can which can give grades to  students according to their scores

let grades = Number(prompt("Enter your marks"));

if(grades >= 80 && grades<=100) {
    console .log("A");
}
 else if(grades >= 70 && grades <= 79){
    console.log("B");
}
else if(grades >= 60 && grades <= 69){
    console.log("c");
}
else if( grades >= 40 && grades <= 59){
   
 console.log("D");
}
else if( grades >=0 && grades <= 39){
    console.log("F")
}
else {
    console.log("invalid");
}

console.log("Marks:",grades);

