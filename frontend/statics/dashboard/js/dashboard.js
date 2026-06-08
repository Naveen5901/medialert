// Dashboard Welcome Message

window.onload = function(){

    console.log("Dashboard Loaded");

};

// Simple Greeting

function showGreeting(){

    let hour = new Date().getHours();

    let message = "";

    if(hour < 12){

        message = "Good Morning";

    }
    else if(hour < 18){

        message = "Good Afternoon";

    }
    else{

        message = "Good Evening";

    }

    console.log(message);

}