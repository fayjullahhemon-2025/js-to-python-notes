/**
 * In Js, for slicing string, we use slice() function. which takes starting index and ending index. 
 * like str.slice(1,4) where the starting index is 1 and ending index is 4 where the sliced string will contain index 1 to 3. 
 * example: 
 */
let name = "MD Fayjullah Haque Emon"
console.log("First name: ",name.slice(0,13)) //Md Fayjullah
console.log("Middle Name: ",name.slice(13,19)) //Haque
console.log("Last Name: ",name.slice(19,24))

/**
 * Reverse a string
 */

console.log(name.split("").reverse().join(""))