//for-of loop
// let str = "ganeshji";
// let size = 0;
// for (let i of str) {
//     console.log("i = ",i);
//     size++;
// }
// console.log("string size = ",size);
//for-in loop
let student = {
    name : "Rahul pandey",
    age : 20,
    cgpa : 7.5,
    isPass : true,
};
for(let key in student){
    console.log(key,"value=",student[key]);
}