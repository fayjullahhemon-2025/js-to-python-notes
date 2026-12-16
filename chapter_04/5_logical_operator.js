/**
 * Logical operators are &&(and),||(or),!(not)
 */
a=2
b=1
console.log(a>b && a===2)//true
console.log(a>b && a===3)//false
console.log(a>b || a===2)//true
console.log(a<b || a===3)//false
console.log(!b || a===3)//false