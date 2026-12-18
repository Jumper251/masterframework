function generateCouponCode(length = 8, characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789') {
    let couponCode = '';
    for (let i = 0; i < length; i++) {
        couponCode += characters.charAt(Math.floor(Math.random() * characters.length));
    }
    return couponCode;
}

function generateCouponData(code, discount, expirationDate) {
    return {
        code,
        discount: `${discount}% off`,
        expirationDate: new Date(expirationDate).toISOString().split('T')[0]
    };
}

function createCouponDatabase() {
    const coupons = [];
    for (let i = 0; i < 10; i++) {
        const code = generateCouponCode();
        const discount = Math.floor(Math.random() * 100) + 1;
        const expirationDate = new Date(Date.now() + Math.floor(Math.random() * 900000000)).toISOString().split('T')[0];
        coupons.push(generateCouponData(code, discount, expirationDate));
    }
    return coupons;
}

const coupons = createCouponDatabase();
console.log(coupons);
