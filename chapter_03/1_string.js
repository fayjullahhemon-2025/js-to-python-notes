/**
 * How string works
 */

let ch = 'A'
let asciiCode = ch.charCodeAt(0)
let asciiCode2 = ch.codePointAt(0)
console.log(asciiCode)
console.log(asciiCode2)
let asciiCode3 = 66
let ch2 = String.fromCharCode(asciiCode3)
let ch3 = String.fromCodePoint(asciiCode3)
console.log(ch2)
console.log(ch3)