function generateVerificationCode(length = 6) {
  const characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
  let verificationCode = '';

  for (let i = 0; i < length; i++) {
    verificationCode += characters.charAt(Math.floor(Math.random() * characters.length));
  }

  return verificationCode;
}

// Example usage:
console.log(generateVerificationCode());
function generateVerificationCodeWithDigitsOnly(length = 6) {
  const digits = '0123456789';
  let verificationCode = '';

  for (let i = 0; i < length; i++) {
    verificationCode += digits.charAt(Math.floor(Math.random() * digits.length));
  }

  return verificationCode;
}

// Example usage:
console.log(generateVerificationCodeWithDigitsOnly());
class TwoFactorAuth {
  constructor() {
    this.secretKey = crypto.randomBytes(16).toString('hex');
    this.code = '';
  }

  generateCode(length = 6) {
    this.code = this.generateVerificationCode(length);
    return this.code;
  }

  verifyCode(code) {
    return this.code === code;
  }

  generateVerificationCode(length = 6) {
    const characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
    let verificationCode = '';

    for (let i = 0; i < length; i++) {
      verificationCode += characters.charAt(Math.floor(Math.random() * characters.length));
    }

    return verificationCode;
  }
}

const twoFactorAuth = new TwoFactorAuth();
const verificationCode = twoFactorAuth.generateCode();
console.log(verificationCode);

// Example usage:
console.log(twoFactorAuth.verifyCode(verificationCode));
class QRCodeGenerator {
  constructor(secretKey) {
    this.secretKey = secretKey;
  }

  generateQRCode() {
    const uri = `otpauth://totp/example:${secretKey}?secret=${secretKey}&issuer=example`;
    const qrCode = new QRCode('my-qrcode', uri);

    // Generate QR code image
    console.log(qrCode);
  }
}

const qrCodeGenerator = new QRCodeGenerator('your-secret-key');
qrCodeGenerator.generateQRCode();
