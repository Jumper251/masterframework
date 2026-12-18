function generatePassword(length = 12) {
  const characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()_+~`|}{[]:;?><,./-='
  let password = ''

  for (let i = 0; i < length; i++) {
    const randomIndex = Math.floor(Math.random() * characters.length)
    password += characters[randomIndex]
  }

  return password
}

console.log(generatePassword())
console.log(generatePassword(16))
console.log(generatePassword(20))
const crypto = require('crypto')

function generatePassword(length = 12) {
  const characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()_+~`|}{[]:;?><,./-='
  let password = ''

  for (let i = 0; i < length; i++) {
    const randomIndex = crypto.randomBytes(1).readUInt8(0) % characters.length
    password += characters[randomIndex]
  }

  return password
}

console.log(generatePassword())
console.log(generatePassword(16))
console.log(generatePassword(20))
const bcrypt = require('bcrypt')

function generatePassword(length = 12) {
  const salt = bcrypt.genSaltSync(length)
  const password = bcrypt.hashSync('password', salt)

  return password
}

console.log(generatePassword())
console.log(generatePassword(16))
console.log(generatePassword(20))
