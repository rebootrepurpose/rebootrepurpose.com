---
title: "Contact"
intro: "Have questions about our services, workshops, or hardware donation? We'd love to hear from you."
description: "Contact Reboot Repurpose for hardware donations, tech services, or workshop enrollment. We typically respond within 24 hours on business days."
---

<div class="contact-grid">
  {{< contact-card >}}

  <div>
    <h3>Send Us a Message</h3>
    <p class="form-note">Fill out the form below and we'll get back to you as soon as possible. (Parents and guardians: please include your contact details.)</p>
    <!--
      FORM SETUP: create a free form endpoint at https://formspree.io,
      then replace YOUR_FORM_ID below with your form ID.
      Until then, visitors can also email us directly (link above).
    -->
    <form class="contact-form" action="https://formspree.io/f/YOUR_FORM_ID" method="POST">
      <div class="hp-wrap" aria-hidden="true">
        <label for="cf-website">Website (leave this field empty)</label>
        <input id="cf-website" type="text" name="_gotcha" tabindex="-1" autocomplete="off">
      </div>
      <div>
        <label for="cf-name">Your name</label>
        <input id="cf-name" type="text" name="name" autocomplete="name" required>
      </div>
      <div>
        <label for="cf-email">Your email</label>
        <input id="cf-email" type="email" name="email" autocomplete="email" required>
      </div>
      <div>
        <label for="cf-topic">What's this about?</label>
        <select id="cf-topic" name="topic">
          <option value="donation">Hardware donation</option>
          <option value="services">Tech services</option>
          <option value="workshops">Workshop enrollment</option>
          <option value="other">Something else</option>
        </select>
      </div>
      <div>
        <label for="cf-message">Message</label>
        <textarea id="cf-message" name="message" required></textarea>
      </div>
      <div>
        <button class="btn btn-primary" type="submit">Send Message</button>
      </div>
    </form>
  </div>
</div>