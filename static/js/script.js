console.log("RailMeal Loaded");



document.querySelectorAll(".add-cart-btn").forEach(button=>{

button.onclick=function(){

let foodId=this.dataset.id;

fetch("/cart/add/"+foodId+"/")

.then(response=>response.json())

.then(data=>{

if(data.success){

this.innerHTML="✓ Added";

this.classList.remove("btn-warning");

this.classList.add("btn-success");

document.getElementById("cart-count").innerHTML=data.cart_count;

}

});

}

});





const payBtn = document.getElementById("rzp-button");

if (payBtn) {

    payBtn.addEventListener("click", function (e) {

        const paymentMethod = document.querySelector(
            'input[name="payment_method"]:checked'
        ).value;

        // COD
        if (paymentMethod === "cod") {
            return; // Allow the form to submit normally
        }

        // Razorpay
        e.preventDefault();

        var options = {
            key: payBtn.dataset.key,
            amount: payBtn.dataset.amount,
            currency: "INR",
            name: "RailMeal",
            description: "Food Order",
            order_id: payBtn.dataset.order,

            handler: function (response) {

                document.getElementById("payment-form").submit();

            }
        };

        var rzp = new Razorpay(options);
        rzp.open();

    });

}

document.addEventListener("DOMContentLoaded", function () {

    document.querySelectorAll(".add-cart-btn").forEach(button => {

        button.addEventListener("click", function () {

            let foodId = this.dataset.id;
            let btn = this;

            fetch(`/cart/add/${foodId}/`)
                .then(response => response.json())
                .then(data => {

                    if (data.different_restaurant) {

                        if (confirm(data.message + "\n\nReplace existing cart?")) {

                            fetch(`/cart/replace/${foodId}/`)
                                .then(response => response.json())
                                .then(result => {

                                    if (result.success) {

                                        btn.innerHTML = "✓ Added";
                                        btn.classList.remove("btn-warning");
                                        btn.classList.add("btn-success");

                                        document.getElementById("cart-count").innerText = result.cart_count;
                                    }

                                });

                        }

                        return;
                    }

                    if (data.success) {

                        btn.innerHTML = "✓ Added";
                        btn.classList.remove("btn-warning");
                        btn.classList.add("btn-success");

                        document.getElementById("cart-count").innerText = data.cart_count;

                    }

                });

        });

    });

});



function scrollRestaurants(distance){

    document.getElementById("restaurantContainer").scrollBy({

        left: distance,

        behavior: "smooth"

    });

}