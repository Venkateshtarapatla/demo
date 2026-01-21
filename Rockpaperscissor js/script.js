let userscore = 0;
let computerScore = 0;

const choices = document.querySelectorAll(".choice");
const msg = document.querySelector("#msg")
const userScorepara = document.querySelector("#user-score")
const computerScorepara = document.querySelector("#computer-score")


const gencompChoice = () => {
  const options = ["rock", "paper", "scissor"];
  const ranIndx = Math.floor(Math.random() * 3);
  return options[ranIndx];
};
const drawGame = () => {
  msg.innerText = "Draw! Play again"
  msg.style.backgroundColor = "#081b31"
};
const showWinner = (userwin , userchoice , compchoice) => {
  if(userwin){
    userscore++
    userScorepara.innerText = userscore
    msg.innerText = `You Win! Your ${userchoice} beats ${compchoice}`
    msg.style.backgroundColor = "Green"
  }else{
    computerScore++
    computerScorepara.innerText = computerScore
    msg.innerText = `You Lose! ${compchoice} beats Your ${userchoice}`
    msg.style.backgroundColor = "Red"
  }

}

const playGame = (userchoice) => {
  //general computer choice
  const compchoice = gencompChoice();
  if (userchoice === compchoice) {
    //call draw game (create draw game function)
    drawGame();
  } else {
    let userwin = true;
    if (userchoice === "rock") {
      // possibe outcomes (scissor,paper)
      userwin = compchoice === "paper" ? false : true;
    } else if (userchoice === "paper") {
      //possible outcomes (rock,scissor)
      userwin = compchoice === "scissor" ? false : true;
    } else {
      // possible outcome (rock,paper)
      userwin = compchoice === "rock" ? false : true;
    }
    showWinner(userwin, userchoice , compchoice);
  }
};

choices.forEach((choice) => {
  choice.addEventListener("click", () => {
    const userchoice = choice.getAttribute("id");
    playGame(userchoice);
    //generate computer choice using another funtion
  });
});
