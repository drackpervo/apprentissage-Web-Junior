const number = document.querySelector(".number")
const min = document.querySelector("#minus")
const max = document.querySelector("#maxis")

console.log(number, min, max)

min.addEventListener('click', () => {
    if (Number(number.textContent) > 0) {
        number.textContent = Number(number.textContent) -1
    }
    
})

max.addEventListener('click', () => {
    number.textContent = Number(number.textContent) + 1
})

const pervez = 1 + 2 + 3
{{console.log(pervez)}}