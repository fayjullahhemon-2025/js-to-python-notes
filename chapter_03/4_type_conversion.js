/**
 * In Js, there are two types of type conversation. 1.Explicit and 2. Implicit(type coercion )
 */

//Explicit
console.log(Number("42"));    // 42
console.log(Number("abc"));   // NaN
console.log(String(123));     // "123"
console.log(Boolean(""));     // false
console.log(Boolean([]));     // true (arrays and objects are truthy in JS)
console.log(Boolean({}));     // true (arrays and objects are truthy in JS)

//implicit

console.log("5"+3) //53
console.log("5"-3) //2
console.log("5"*3) //15
console.log("5"/3) //1.666....
console.log(true+1) //2
console.log(false-1) //-1
console.log([]+{}) //[object Object]