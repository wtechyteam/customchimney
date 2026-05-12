if (empty($_POST['email']) ||
(substr_count($_POST['email'],
'@')! = 1) ) {
$problem = true;
print '<p class="warning">Please enter your email address!</p>';
}
if (!$problem) {	//if no errors exist, print a message
print '<p>Your message will be sent</p>';
}
//send the email
$body ="Thanks, {$_POST['$name']}, I will contact you soon";
mail($_POST['email'],'contact form message',$body,'from: jgosnell32@gmail.com');