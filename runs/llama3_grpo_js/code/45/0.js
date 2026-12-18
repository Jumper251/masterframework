function generateCouponCode(length) {
    let characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
    let code = '';

    for (let i = 0; i < length; i++) {
        code += characters.charAt(Math.floor(Math.random() * characters.length));
    }

    return code;
}

function generatePromoCode() {
    let discount = Math.floor(Math.random() * 100);
    let code = generateCouponCode(8);
    let discountType = Math.floor(Math.random() * 3); // 0 = percentage, 1 = fixed amount, 2 = buy one get one free

    if (discountType === 0) {
        return {
            code,
            discount: `${discount}% off`,
            type: 'percentage'
        };
    } else if (discountType === 1) {
        return {
            code,
            discount: `$${discount}`,
            type: 'fixed'
        };
    } else {
        return {
            code,
            discount: 'BOGO',
            type: 'buy one get one free'
        };
    }
}

// Example usage
let promoCode = generatePromoCode();
console.log(promoCode);
